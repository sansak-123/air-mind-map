const cy = cytoscape({
  container: document.getElementById('cy'),
  style: [
    { selector: 'node', style: { 'background-color': '#00f', 'label': 'data(id)' } },
    { selector: 'edge', style: { 'width': 2, 'line-color': '#0f0' } }
  ],
  elements: [],
  layout: { name: 'grid' }
});

let lastActionTime = 0;

// Connect to backend
const socket = io();

socket.on('gesture', (data) => {
  const gesture = data.type;
  const now = Date.now();

  if (gesture === 'POINT_LEFT' && now - lastActionTime > 1000) {
    const id = "Node" + (cy.nodes().length + 1);
    cy.add({ data: { id } });
    cy.layout({ name: 'grid' }).run();
    lastActionTime = now;
  }

  if (gesture === 'PINCH' && cy.nodes().length > 1 && now - lastActionTime > 1500) {
    const nodes = cy.nodes();
    if (nodes.length >= 2) {
      cy.add({ data: { id: `e${nodes.length}`, source: nodes[nodes.length-2].id(), target: nodes[nodes.length-1].id() }});
      cy.layout({ name: 'grid' }).run();
      lastActionTime = now;
    }
  }

  if (gesture === 'OPEN_PALM') {
    console.log("OPEN_PALM detected - you can collapse/expand nodes here");
  }
});
