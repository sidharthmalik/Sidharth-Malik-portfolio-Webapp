// Flowing-line hero (canvas). Respects reduced motion.
(function () {
  var c = document.getElementById("flow");
  if (!c) return;
  var x = c.getContext("2d"), W, H, N = 120, t = 0, d = window.devicePixelRatio || 1;
  var still = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  function size() { var r = c.getBoundingClientRect(); W = c.width = r.width * d; H = c.height = r.height * d; draw(); }
  function draw() {
    x.clearRect(0, 0, W, H);
    var ox = 0, oy = H * 0.5;
    for (var i = 0; i < N; i++) {
      var k = (i / (N - 1)) * 2 - 1, w = Math.sin(t + i * 0.2) * 0.03;
      var ex = W * (0.8 + 0.25 * Math.abs(k)), ey = oy + k * H * (0.7 + w);
      var g = x.createLinearGradient(0, 0, ex, 0);
      g.addColorStop(0, "rgba(221,214,254,.95)"); g.addColorStop(0.55, "rgba(139,92,246,.55)"); g.addColorStop(1, "rgba(79,70,229,0)");
      x.strokeStyle = g; x.lineWidth = d * (0.5 + (1 - Math.abs(k)) * 0.9);
      x.beginPath(); x.moveTo(ox, oy); x.bezierCurveTo(W * 0.38, oy, W * 0.3, ey, ex, ey); x.stroke();
    }
    t += 0.012;
    if (!still) requestAnimationFrame(draw);
  }
  window.addEventListener("resize", size);
  size();
})();
