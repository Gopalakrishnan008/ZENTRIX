/**
 * ZENTRIX — Client-side experience layer
 *  - Boot sequence, scroll progress, cursor spotlight
 *  - Canvas: particle network + matrix rain with scroll/mouse parallax
 *  - Multi-layer scroll parallax (orbs, grid floor, headers)
 *  - Scroll-reveal with stagger, 3D card tilt, animated counters
 *  - Original behaviour kept: flash auto-dismiss, form loading state, resolve confirm
 */
(function () {
    "use strict";

    var reduceMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    var finePointer  = window.matchMedia("(pointer: fine)").matches;
    var root = document.documentElement;

    var scrollY = window.scrollY || 0;
    var mouse = { x: window.innerWidth / 2, y: window.innerHeight / 2, nx: 0, ny: 0 };

    function clamp(v, a, b) { return Math.max(a, Math.min(b, v)); }

    /* ── Boot loader (first visit per tab session only) ─────────────────── */
    function initBoot() {
        var boot = document.querySelector(".boot");
        if (!boot) return;
        var seen = false;
        try { seen = sessionStorage.getItem("zx-booted") === "1"; } catch (e) {}
        if (seen || reduceMotion) { boot.remove(); return; }

        var label = boot.querySelector(".boot-text");
        var steps = ["Initializing core", "Loading threat engine", "Calibrating sensors", "Secure channel ready"];
        var i = 0;
        var iv = setInterval(function () {
            i++;
            if (label && steps[i]) label.textContent = steps[i];
            if (i >= steps.length) clearInterval(iv);
        }, 260);
        setTimeout(function () {
            boot.classList.add("done");
            setTimeout(function () { boot.remove(); }, 800);
            try { sessionStorage.setItem("zx-booted", "1"); } catch (e) {}
        }, 1250);
    }

    /* ── Scroll progress bar ────────────────────────────────────────────── */
    var progressEl;
    function updateProgress() {
        if (!progressEl) return;
        var max = document.documentElement.scrollHeight - window.innerHeight;
        progressEl.style.transform = "scaleX(" + (max > 0 ? clamp(scrollY / max, 0, 1) : 0) + ")";
    }

    /* ── Background canvas: particle network + matrix rain ──────────────── */
    var canvas, ctx, W = 0, H = 0, DPR = 1, particles = [], drops = [], colW = 18;
    var CHARS = "01アイウエオカキクケコサシスセソ<>/{}[];:=+*#$%";

    function sizeCanvas() {
        DPR = Math.min(window.devicePixelRatio || 1, 2);
        W = window.innerWidth; H = window.innerHeight;
        canvas.width = W * DPR; canvas.height = H * DPR;
        ctx.setTransform(DPR, 0, 0, DPR, 0, 0);

        var count = clamp(Math.floor((W * H) / 16000), 30, 110);
        particles = [];
        for (var i = 0; i < count; i++) {
            particles.push({
                x: Math.random() * W, y: Math.random() * H,
                vx: (Math.random() - .5) * .35, vy: (Math.random() - .5) * .35,
                z: Math.random() * .9 + .1,           // depth → parallax factor
                r: Math.random() * 1.6 + .6,
                hue: Math.random() < .7 ? 165 : (Math.random() < .5 ? 190 : 265)
            });
        }
        var cols = Math.floor(W / colW);
        drops = [];
        for (var c = 0; c < cols; c++) {
            drops.push({ y: Math.random() * -H, s: Math.random() * 1.4 + .6, on: Math.random() < .22 });
        }
    }

    function drawFx() {
        ctx.clearRect(0, 0, W, H);

        /* matrix rain – faint columns on the right-hand depth plane */
        ctx.font = "13px 'JetBrains Mono', Consolas, monospace";
        var rainShift = -scrollY * .08;
        for (var c = 0; c < drops.length; c++) {
            var d = drops[c];
            if (!d.on) continue;
            var x = c * colW;
            var y = d.y + rainShift;
            for (var t = 0; t < 14; t++) {
                var a = (1 - t / 14) * .16;
                ctx.fillStyle = t === 0 ? "rgba(190,255,230,.55)" : "rgba(0,255,163," + a.toFixed(3) + ")";
                var ch = CHARS.charAt((Math.random() * CHARS.length) | 0);
                var yy = ((y - t * 16) % (H + 300)) ;
                if (yy < -20) yy += H + 300;
                ctx.fillText(ch, x, yy);
            }
            d.y += d.s * 1.6;
            if (d.y > H + 300) { d.y = -40; d.on = Math.random() < .35; }
            if (Math.random() < .002) d.on = !d.on;
        }

        /* particles with depth-based scroll + mouse parallax */
        var linkDist = 130;
        var px = [], py = [];
        for (var i = 0; i < particles.length; i++) {
            var p = particles[i];
            p.x += p.vx; p.y += p.vy;
            if (p.x < -20) p.x = W + 20; else if (p.x > W + 20) p.x = -20;
            if (p.y < -20) p.y = H + 20; else if (p.y > H + 20) p.y = -20;

            var sx = p.x + mouse.nx * 40 * p.z;
            var sy = ((p.y - scrollY * .22 * p.z) % H + H) % H + mouse.ny * 40 * p.z;

            /* mouse repulsion */
            var dx = sx - mouse.x, dy = sy - mouse.y, md = Math.sqrt(dx * dx + dy * dy);
            if (md < 140 && md > 0) { var f = (140 - md) / 140; sx += dx / md * f * 26; sy += dy / md * f * 26; }

            px[i] = sx; py[i] = sy;
            ctx.beginPath();
            ctx.arc(sx, sy, p.r * (.6 + p.z), 0, 6.2832);
            ctx.fillStyle = "hsla(" + p.hue + ",100%,65%," + (.35 + p.z * .5).toFixed(2) + ")";
            ctx.shadowColor = "hsla(" + p.hue + ",100%,60%,.9)";
            ctx.shadowBlur = 8;
            ctx.fill();
        }
        ctx.shadowBlur = 0;

        for (var a1 = 0; a1 < particles.length; a1++) {
            for (var b = a1 + 1; b < particles.length; b++) {
                var ddx = px[a1] - px[b], ddy = py[a1] - py[b];
                var dist = ddx * ddx + ddy * ddy;
                if (dist < linkDist * linkDist) {
                    var o = (1 - Math.sqrt(dist) / linkDist) * .28;
                    ctx.strokeStyle = "rgba(0,229,255," + o.toFixed(3) + ")";
                    ctx.lineWidth = .7;
                    ctx.beginPath(); ctx.moveTo(px[a1], py[a1]); ctx.lineTo(px[b], py[b]); ctx.stroke();
                }
            }
            /* links to cursor */
            var mx = px[a1] - mouse.x, my = py[a1] - mouse.y, mdist = Math.sqrt(mx * mx + my * my);
            if (mdist < 170) {
                ctx.strokeStyle = "rgba(0,255,163," + ((1 - mdist / 170) * .5).toFixed(3) + ")";
                ctx.lineWidth = .9;
                ctx.beginPath(); ctx.moveTo(px[a1], py[a1]); ctx.lineTo(mouse.x, mouse.y); ctx.stroke();
            }
        }
    }

    /* ── Parallax layers ────────────────────────────────────────────────── */
    var orbs = [], gridFloor, headerParts = [];
    var smooth = { sy: 0, nx: 0, ny: 0 };

    function applyParallax() {
        smooth.sy += (scrollY - smooth.sy) * .09;
        smooth.nx += (mouse.nx - smooth.nx) * .06;
        smooth.ny += (mouse.ny - smooth.ny) * .06;

        var speeds = [-.18, .12, -.3];
        for (var i = 0; i < orbs.length; i++) {
            var tx = smooth.nx * (30 + i * 22) * (i % 2 ? -1 : 1);
            var ty = smooth.sy * speeds[i] + smooth.ny * (30 + i * 18);
            orbs[i].style.transform = "translate3d(" + tx.toFixed(1) + "px," + ty.toFixed(1) + "px,0) scale(" + (1 + smooth.sy * .00018).toFixed(3) + ")";
        }
        if (gridFloor) {
            gridFloor.style.transform = "perspective(500px) rotateX(" + clamp(62 - smooth.sy * .012, 48, 62).toFixed(2) +
                "deg) translate3d(" + (smooth.nx * -30).toFixed(1) + "px," + (smooth.sy * .05).toFixed(1) + "px,0)";
        }
        for (var h = 0; h < headerParts.length; h++) {
            var hp = headerParts[h];
            var shift = clamp(smooth.sy, 0, 500);
            hp.el.style.transform = "translate3d(0," + (shift * hp.k).toFixed(1) + "px,0)";
            hp.el.style.opacity = String(clamp(1 - shift / 520, .25, 1));
        }
    }

    /* ── Master animation loop ──────────────────────────────────────────── */
    var ticking = false;
    function frame() {
        applyParallax();
        if (ctx && !document.hidden) drawFx();
        requestAnimationFrame(frame);
    }

    /* ── Scroll reveal ──────────────────────────────────────────────────── */
    function initReveal() {
        var targets = [];
        function tag(selector, mode) {
            document.querySelectorAll(selector).forEach(function (el) {
                if (el.hasAttribute("data-reveal")) return;
                el.setAttribute("data-reveal", mode || "up");
                targets.push(el);
            });
        }
        tag(".content .page-header", "left");
        tag(".info-banner, .success-banner");
        tag(".cards > .card");
        tag(".tool-grid > *:nth-child(odd)", "left");
        tag(".tool-grid > *:nth-child(even)", "right");
        tag(".dashboard-grid > *:nth-child(odd)", "left");
        tag(".dashboard-grid > *:nth-child(even)", "right");
        tag(".content > .panel, .content > section.panel, .content > form.panel, .content > .filter-bar");

        /* stagger siblings */
        document.querySelectorAll(".cards, .tool-grid, .dashboard-grid, .summary-grid").forEach(function (g) {
            Array.prototype.forEach.call(g.children, function (c, i) { c.style.setProperty("--d", (i * 90) + "ms"); });
        });
        document.querySelectorAll(".summary-grid .metric, .timeline-item, .compact-item").forEach(function (el, i) {
            if (!el.hasAttribute("data-reveal")) { el.setAttribute("data-reveal", "up"); targets.push(el); }
            el.style.setProperty("--d", ((i % 8) * 70) + "ms");
        });
        document.querySelectorAll("tbody tr").forEach(function (tr, i) {
            tr.setAttribute("data-row", "");
            tr.style.setProperty("--d", ((i % 14) * 45) + "ms");
            targets.push(tr);
        });

        if (reduceMotion || !("IntersectionObserver" in window)) {
            targets.forEach(function (t) { t.classList.add("in"); });
            return;
        }
        var io = new IntersectionObserver(function (entries) {
            entries.forEach(function (e) {
                if (e.isIntersecting) {
                    e.target.classList.add("in");
                    if (e.target.classList.contains("card")) countUp(e.target.querySelector("p"));
                    io.unobserve(e.target);
                }
            });
        }, { threshold: .12, rootMargin: "0px 0px -6% 0px" });
        targets.forEach(function (t) { io.observe(t); });
    }

    /* ── Animated counters ──────────────────────────────────────────────── */
    function countUp(el) {
        if (!el || el.dataset.counted) return;
        var txt = el.textContent.trim();
        if (!/^\d+$/.test(txt)) return;
        el.dataset.counted = "1";
        var target = parseInt(txt, 10), dur = 1300, t0 = performance.now();
        if (reduceMotion || target === 0) return;
        (function step(now) {
            var p = clamp((now - t0) / dur, 0, 1);
            el.textContent = Math.round(target * (1 - Math.pow(1 - p, 4)));
            if (p < 1) requestAnimationFrame(step); else el.textContent = String(target);
        })(t0);
    }

    /* ── Glass spotlight + 3D tilt ──────────────────────────────────────── */
    function initGlassInteractions() {
        if (!finePointer) return;
        document.querySelectorAll(".card, .panel").forEach(function (el) {
            el.addEventListener("mousemove", function (e) {
                var r = el.getBoundingClientRect();
                el.style.setProperty("--gx", (e.clientX - r.left) + "px");
                el.style.setProperty("--gy", (e.clientY - r.top) + "px");
                if (el.classList.contains("card") && !reduceMotion) {
                    var px = (e.clientX - r.left) / r.width - .5, py = (e.clientY - r.top) / r.height - .5;
                    el.classList.add("tilting");
                    el.style.setProperty("--ry", (px * 14).toFixed(2) + "deg");
                    el.style.setProperty("--rx", (-py * 14).toFixed(2) + "deg");
                }
            });
            el.addEventListener("mouseleave", function () {
                el.classList.remove("tilting");
                el.style.setProperty("--rx", "0deg"); el.style.setProperty("--ry", "0deg");
            });
        });
    }

    /* ── Button ripple ──────────────────────────────────────────────────── */
    function initRipple() {
        document.querySelectorAll(".primary-button, .secondary-button").forEach(function (btn) {
            btn.style.position = btn.style.position || "relative";
            btn.style.overflow = "hidden";
            btn.addEventListener("click", function (e) {
                var r = btn.getBoundingClientRect(), s = Math.max(r.width, r.height);
                var rip = document.createElement("span");
                rip.className = "ripple";
                rip.style.width = rip.style.height = s + "px";
                rip.style.left = (e.clientX - r.left - s / 2) + "px";
                rip.style.top  = (e.clientY - r.top - s / 2) + "px";
                btn.appendChild(rip);
                setTimeout(function () { rip.remove(); }, 700);
            });
        });
    }

    /* ── Original behaviour (unchanged) ─────────────────────────────────── */
    function initOriginal() {
        document.querySelectorAll(".flash").forEach(function (el) {
            setTimeout(function () {
                el.style.transition = "opacity .5s";
                el.style.opacity = "0";
                setTimeout(function () { el.remove(); }, 500);
            }, 6000);
        });

        document.querySelectorAll("form").forEach(function (form) {
            form.addEventListener("submit", function () {
                var btn = form.querySelector(".primary-button[type='submit']");
                if (!btn) return;
                var original = btn.textContent;
                btn.disabled = true;
                btn.textContent = "Working…";
                setTimeout(function () { btn.disabled = false; btn.textContent = original; }, 60000);
            });
        });

        document.querySelectorAll(".btn-resolve").forEach(function (btn) {
            btn.addEventListener("click", function (e) {
                if (!confirm("Mark this alert as resolved?")) e.preventDefault();
            });
        });
    }

    /* ── Init ───────────────────────────────────────────────────────────── */
    document.addEventListener("DOMContentLoaded", function () {
        progressEl = document.querySelector(".scroll-progress");
        canvas = document.getElementById("fx-canvas");
        orbs = Array.prototype.slice.call(document.querySelectorAll(".orb"));
        gridFloor = document.querySelector(".grid-floor");
        document.querySelectorAll(".page-header").forEach(function (h) {
            if (h.children[0]) headerParts.push({ el: h.children[0], k: .35 });
            if (h.children[1]) headerParts.push({ el: h.children[1], k: .15 });
        });
        var glow = document.querySelector(".cursor-glow");

        initBoot();
        initOriginal();
        initReveal();
        initGlassInteractions();
        initRipple();

        if (canvas && !reduceMotion) {
            ctx = canvas.getContext("2d");
            sizeCanvas();
            var rt;
            window.addEventListener("resize", function () { clearTimeout(rt); rt = setTimeout(sizeCanvas, 150); });
        }

        window.addEventListener("scroll", function () { scrollY = window.scrollY; updateProgress(); }, { passive: true });
        window.addEventListener("mousemove", function (e) {
            mouse.x = e.clientX; mouse.y = e.clientY;
            mouse.nx = (e.clientX / window.innerWidth - .5) * 2;
            mouse.ny = (e.clientY / window.innerHeight - .5) * 2;
            if (glow) { root.style.setProperty("--mx", e.clientX + "px"); root.style.setProperty("--my", e.clientY + "px"); }
        }, { passive: true });

        updateProgress();
        if (!reduceMotion) requestAnimationFrame(frame);
    });
})();
