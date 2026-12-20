/* Topology-based layout for the knowledge graph canvas. */
const GRAPH_GOLDEN_ANGLE = Math.PI * (3 - Math.sqrt(5));

function buildGraphLayout(nodes, links, aspect) {
  const adjacency = new Map(nodes.map(node => [node, new Set()]));
  for (const {sourceNode, targetNode} of links) {
    if (sourceNode === targetNode) continue;
    adjacency.get(sourceNode).add(targetNode);
    adjacency.get(targetNode).add(sourceNode);
  }
  const components = [];
  const roots = [...nodes].sort((a, b) => adjacency.get(b).size - adjacency.get(a).size ||
    String(a.id).localeCompare(String(b.id)));
  for (const root of roots) {
    if (root.component) continue;
    const component = {nodes: [root], links: [], x: 0, y: 0};
    components.push(component);
    Object.assign(root, {component, x: 0, y: 0, vx: 0, vy: 0, degree: adjacency.get(root).size});
    for (let index = 0; index < component.nodes.length; index++) {
      const parent = component.nodes[index];
      const children = [...adjacency.get(parent)].filter(node => !node.component)
        .sort((a, b) => adjacency.get(b).size - adjacency.get(a).size || String(a.id).localeCompare(String(b.id)));
      const outward = parent === root ? 0 : Math.atan2(parent.y, parent.x);
      children.forEach((node, childIndex) => {
        const angle = parent === root
          ? childIndex * GRAPH_GOLDEN_ANGLE
          : outward + ((childIndex * 0.61803398875) % 1 - 0.5) * 2.9;
        const distance = 30 + 9 * Math.sqrt(childIndex);
        Object.assign(node, {
          component, degree: adjacency.get(node).size, vx: 0, vy: 0,
          x: parent.x + distance * Math.cos(angle),
          y: parent.y + distance * Math.sin(angle),
        });
        component.nodes.push(node);
      });
    }
  }
  for (const link of links) {
    if (link.sourceNode === link.targetNode) continue;
    link.sourceNode.component.links.push(link);
    const degrees = link.sourceNode.degree + link.targetNode.degree;
    link.length = (link.type === 'REPORTS' ? 46 : 30) + Math.min(20, 4 * Math.log1p(degrees));
  }
  packGraphComponents(components, aspect);
  return components;
}

function graphBounds(nodes) {
  const bounds = {minX: Infinity, minY: Infinity, maxX: -Infinity, maxY: -Infinity};
  for (const node of nodes) {
    bounds.minX = Math.min(bounds.minX, node.x);
    bounds.minY = Math.min(bounds.minY, node.y);
    bounds.maxX = Math.max(bounds.maxX, node.x);
    bounds.maxY = Math.max(bounds.maxY, node.y);
  }
  return bounds;
}

function packGraphComponents(components, aspect) {
  const groups = components.map(component => {
    const {minX, minY, maxX, maxY} = graphBounds(component.nodes);
    const gap = component.nodes.length > 1 ? 64 : 28;
    return {component, minX, minY, width: maxX - minX + gap, height: maxY - minY + gap, gap};
  }).sort((a, b) => b.height - a.height || b.width - a.width);
  const area = groups.reduce((total, group) => total + group.width * group.height, 0);
  const rowWidth = groups.reduce((width, group) => Math.max(width, group.width), Math.sqrt(area * aspect));
  let x = 0, y = 0, rowHeight = 0;
  for (const group of groups) {
    if (x && x + group.width > rowWidth) {
      x = 0;
      y += rowHeight;
      rowHeight = 0;
    }
    const dx = x + group.gap / 2 - group.minX;
    const dy = y + group.gap / 2 - group.minY;
    for (const node of group.component.nodes) {
      node.x += dx;
      node.y += dy;
    }
    group.component.x = x + group.width / 2;
    group.component.y = y + group.height / 2;
    x += group.width;
    rowHeight = Math.max(rowHeight, group.height);
  }
}

function tickGraphLayout(components, fixedNode, temperature) {
  const radius = 52;
  for (const {nodes, links, x, y} of components) {
    if (!links.length) continue;
    const cells = new Map();
    for (const node of nodes) {
      const col = Math.floor(node.x / radius);
      const row = Math.floor(node.y / radius);
      for (let dx = -1; dx <= 1; dx++) for (let dy = -1; dy <= 1; dy++) {
        for (const other of cells.get(`${col + dx}:${row + dy}`) || []) {
          const deltaX = node.x - other.x, deltaY = node.y - other.y;
          const distance = Math.hypot(deltaX, deltaY);
          if (distance >= radius) continue;
          const force = (radius - distance) * 0.042;
          const ux = distance ? deltaX / distance : 1, uy = distance ? deltaY / distance : 0;
          node.vx += ux * force; node.vy += uy * force;
          other.vx -= ux * force; other.vy -= uy * force;
        }
      }
      const key = `${col}:${row}`;
      if (!cells.has(key)) cells.set(key, []);
      cells.get(key).push(node);
    }
    for (const {sourceNode: a, targetNode: b, length} of links) {
      const dx = b.x - a.x, dy = b.y - a.y;
      const distance = Math.max(1, Math.hypot(dx, dy));
      const force = (distance - length) * 0.16;
      a.vx += dx / distance * force; a.vy += dy / distance * force;
      b.vx -= dx / distance * force; b.vy -= dy / distance * force;
    }
    const maxSpeed = 4 + 18 * temperature;
    for (const node of nodes) {
      if (node === fixedNode) {
        node.vx = node.vy = 0;
        continue;
      }
      const inertia = 1 + Math.sqrt(node.degree) * 0.35;
      node.vx = Math.max(-maxSpeed, Math.min(maxSpeed, node.vx / inertia + (x - node.x) * 0.0015)) * 0.7;
      node.vy = Math.max(-maxSpeed, Math.min(maxSpeed, node.vy / inertia + (y - node.y) * 0.0015)) * 0.7;
      node.x += node.vx;
      node.y += node.vy;
    }
  }
}
