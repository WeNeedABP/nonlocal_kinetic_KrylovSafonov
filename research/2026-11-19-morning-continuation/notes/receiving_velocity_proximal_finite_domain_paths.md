# Genuine velocity-proximal paths and almost-everywhere finite fibers

Date: 19 November 2026 UTC. Author: `/root/receiving`.
Identifier: **VCP32**, version 1.1.
Status: actual prelimit path construction and an extended-potential
consequence. The nonexceptional crossing/occupation step remains open.

This uses the nonnegative classical fields and simultaneous spacetime
Gamma limit in EPI32, frozen blob
`5ff5bb53f8b2224129023dda5f0f5a8d09023981`. The actual-path method is
the deterministic part of NSE, `research/2026-11-04-window/
core_native_brownian_center_envelope_law.md`, blob
`15ac751466206b6d6582058b09d1e3eaa28de537`: apply the original source
at each true prelimit winner before passing to a Young measure. The
full-tail negative-curvature calculation is the velocity-only version
of LRS32, blob `83d0d9c242c1f88cb2d42d2ff8632b2f689086c8`.
VPE32, blob `dbe8949595b198bf16b926f677e2d84bd02cc431`, independently
records the exact original spatial projection at lower tests. No
spatial proximal contact or center-density claim is used here.

## 1. Classical contacts and the full source

Write `nu(dw)=|w|^(-d-sigma)dw`, `0<sigma<2`, and suppose h is
nonnegative and classical with the receiving-growth and local
smoothness assumptions of LRS32, in particular locally uniform full-tail
domination. Let R be a nonnegative continuous reserve; R=0 suffices
for the native finite-fiber application. On the source domain suppose

    (partial_t+v.grad_x)h+L_k h <= A-R,
    R>=0,  lambda<=k(t,x,v,w)<=Lambda,  k(w)=k(-w).       (VCP1)

Fix a velocity a and b>0, with no center noise, and define

    M_a(t,x)=inf_v [h(t,x,v)+b|v-a|^2].                  (VCP2)

The infimum is attained, and on a compact set with bounded M its
true winners are compact. At every winner v, putting u=M_a(t,x),

    h(t,x,v)<=u,   b|v-a|^2<=u,
    (delta_w^2 h(t,x,v))_- <= 2 min(b|w|^2,u).           (VCP3)

The first negative-curvature bound follows by using v+w and v-w
as competitors, and the second follows from h>=0. Let

    theta=1-sigma/2,
    K_b=(Lambda+lambda/2) omega_d
                     [1/(2-sigma)+1/sigma] b^(sigma/2),
    A_h(t,x,v)=integral |delta_w^2 h(t,x,v)| nu(dw),

where omega_d is the surface area of the unit sphere. The original
source then gives, at the true winner,

    (partial_t+v.grad_x)h+R+(lambda/4)A_h
                           <=A+K_b M_a^theta.           (VCP4)

Indeed, if P and N denote the integrals of the positive and negative
parts of the paired difference, the left source is at most
`A-(lambda/4)P+(Lambda/2+lambda/4)N`, and

    N<=2 omega_d [1/(2-sigma)+1/sigma]
                                      b^(sigma/2) u^theta.

All marks are retained in VCP4. In particular the positive original
receiving tails are part of the paid cost, not a center-only proxy.

## 2. Construct paths before averaging tied contacts

Fix a classical stage, an entrance (t0,x0) with M_a(t0,x0)<=B, and
a finite duration T. At mesh times choose a true winner v_j and set

    X_(j+1)=X_j+Delta v_j.

The fixed original competitor at that step gives

    M_a(t+Delta,X+Delta v_j)-M_a(t,X)
       <=h(t+Delta,X+Delta v_j,v_j)-h(t,X,v_j)
       =Delta (partial_t+v_j.grad_x)h(t,X,v_j)+o(Delta). (VCP5)

For fixed h the remainder is uniform on a fixed compact contact
set. Apply VCP4 here, before replacing any winner by a mean.
The resulting discrete height bound confines winners and paths;
one can first stop at a larger compact source domain and then take
its honest exit. If the source domain contains the bounds below,
that stop does not occur before T.

Letting the mesh decrease at this fixed classical stage yields an
absolutely continuous path X and a measurable probability kernel
mu_t(dv), supported on the true winners in VCP2, such that

    X'(s)=integral v mu_s(dv)  for almost every s,

    M_a(t0+s,X(s))
      +integral_0^s integral [R+(lambda/4)A_h]
                     (t0+r,X(r),v) mu_r(dv) dr
      <=B+integral_0^s [A+K_b M_a(t0+r,X(r))^theta] dr. (VCP6)

To justify this passage, first work up to a bounded-height compact
stop. Arzela--Ascoli gives uniform convergence of the polygonal
paths, and the compact winner measures have a weakly convergent
subsequence. Continuity of M_a and closedness of its contact graph
identify the support. The original full A_h is continuous on this
fixed-stage contact compact: small marks are controlled by local
C^2 regularity and far marks by the subcritical receiving growth.
Thus all terms pass, initially at rational times and then at every
time by continuity and monotone limits of the positive costs.
The following bound removes the auxiliary height stop.

Define S as the height plus accumulated nonnegative cost in VCP6.
The elementary Bihari estimate used in LRS32 gives

    S(s)<=Y_b(s):=2(B+As)+(2K_b s)^(2/sigma)
                    =2(B+As)+C b s^(2/sigma).           (VCP7)

Consequently, at almost every path time and every retained winner,

    |v-a|, |X'(s)-a| <=sqrt(Y_b(s)/b),

    |X(s)-x0-sa|
       <=s sqrt(2(B+As)/b)+C s^(1+1/sigma).             (VCP8)

The last term survives b tending to infinity at fixed time. An
entrance at a finite value h(t0,x0,a) gives B<=h(t0,x0,a). If only
a different velocity v0 is known to be finite, the honest entrance
bound is `B<=h(t0,x0,v0)+b|v0-a|^2`; that term cannot be dropped
when using a large steering velocity a.

VCP6 is stronger than asserting a differential inclusion with a
convexified contact set. The mean velocity need not itself be a
true winner; the positive source is evaluated at the retained
measure of actual winners. The construction establishes one such
path/measure pair. It does not give this ledger for every solution
of an arbitrary convexified inclusion or any path uniqueness.

## 3. Native Gamma limits: finite points at every path time

Let h_n be one of the actual nonnegative native fields in EPI32,
with uniform source A and exhausting source domains. Let H be its
simultaneous spacetime Gamma limit. Suppose

    H(t0,x0,a)<infinity.

Choose the EPI recovery sequence `(t_n,x_n,a_n)->(t0,x0,a)` along
the already fixed common index sequence. For each fixed b,

    M_(a,n)(t_n,x_n)
       <=h_n(t_n,x_n,a_n)+b|a_n-a|^2
       <=H(t0,x0,a)+o(1).                              (VCP9)

First construct VCP6 at each fixed n; only afterward pass n to
infinity. VCP7--8 give uniform path and velocity compactness on
each fixed short source interval. After a subsequence, X_n tends
uniformly to X, and the winner measures converge weakly.

At every fixed s, choose an actual minimizing velocity for
`M_(a,n)(t_n+s,X_n(s))`. VCP7 bounds its height and velocity.
Compactness and the Gamma lower-bound property therefore give
at least one v_s with

    H(t0+s,X(s),v_s)<=Y_b(s),
    |v_s-a|<=sqrt(Y_b(s)/b).                           (VCP10)

Thus the path remains in the exact finite spatial projection at
every time. The subsequence for this existence statement may
depend on s; the H itself is already fixed, so no new Gamma limit
or unrelated recovery subsequence is substituted.

## 4. Full finite velocity fibers at almost every path time

The retained original curvature in VCP6 improves VCP10. For any
fixed r>0, positivity and VCP7 give at a prelimit true winner

    integral_(|w|>r) [h_n(t,x,v+w)+h_n(t,x,v-w)] nu(dw)
       <=A_(h_n)(t,x,v)+2Y_b(T) nu{|w|>r}.             (VCP11)

Integrate in the actual retained winner measure and in path time.
The right side is uniformly finite by VCP6--7. On every converging
sequence `(s_n,v_n,w_n)->(s,v,w)` the Gamma lower-bound property,
uniform path convergence and `t_n->t0` give

    liminf h_n(t_n+s_n,X_n(s_n),v_n +/- w_n)
       >=H(t0+s,X(s),v +/- w).

The nonnegative varying-integrand form of Fatou/Portmanteau for
the weak measures `ds mu_(n,s)(dv) nu(dw)` on `|w|>r` now yields

    integral_0^T integral mu_s(dv) integral_(|w|>r)
       [H(t0+s,X(s),v+w)+H(t0+s,X(s),v-w)] nu(dw) ds
                         <infinity.                  (VCP12)

One can prove this passage directly by taking lower semicontinuous
bounded minorants on compact sets; the outside-mark measure is
finite, and no signed limit is needed. A countable sequence r
decreasing to zero implies

    for almost every s in (0,T),
    H(t0+s,X(s),u)<infinity for Lebesgue-almost every u. (VCP13)

Indeed, for such s the integral in VCP12 is finite for mu_s-almost
every v and all rational r>0. At one such v its shifted receiving
sets exhaust all velocities apart from a null point. This is an
original velocity fiber at the actual projected position X(s).
It uses the prelimit original curvature budget, not a supposed
lower jet of H along the limiting path.

## 5. The remaining crossing trace

In dimension one, two initial projected finite fibers at the same
time can supply finite velocities with large opposite signs. Taking
b large and then a short crossing time in VCP8 produces continuous
oppositely directed paths, whenever the stated entrance heights
and source compacts permit those choices. Their projected positions
cross. At the crossing VCP10 gives finite original points, but their
original velocities may differ.

VCP13 holds only for almost every path time. A single crossing time
can be exceptional for one or both fibers, so it cannot be used as
an intersection of the two EPI finite domains. The elementary native
separation estimate at nearby common receiving velocities forces
at most a logarithmic lower bound in the spatial distance. Along
a transverse crossing this has the form

    log(1/|X_0(s)-X_1(s)|) comparable to log(1/|s-s_*|),

which is integrable in s. Thus the existing finite curvature ledger
does not itself rule out that exceptional crossing.

The next obligation is an actual family of paths whose crossing
measure is dominated by the original time/winner occupation, or a
stronger use of the signed off-contact equation that excludes these
exceptional projected fibers. Endpoint proximity, a dense family
of paths, or ordinary graph coarea without the domination statement
does not prove it. This is the same trace issue recorded in the
archived rank/crossing attempts. No full target conclusion follows
from VCP10 or VCP13 alone.
