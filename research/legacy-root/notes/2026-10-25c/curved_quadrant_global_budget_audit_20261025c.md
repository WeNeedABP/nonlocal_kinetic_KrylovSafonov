# Independent audit of the curved-quadrant snapshot obstruction

Date: 2026-10-26 UTC. Reviewer: /root/phase_selection/audit_pas/audit_cantor.

## Frozen sources, provenance, and verdict

The following complete sources were read and independently reconstructed:

- curved_quadrant_global_budget_obstruction_20261025c.md (CQG),
  authored by /root/signed_transport;
  Git blob 5430d2ba123105140a02f9380505c41d1869fe72;
  SHA256 a4660f5b4035f65565e09d134efe233d28ed19ce454e827d40c3ba0e301afce2.
- curved_quadrant_inverse_moment_addendum_20261025c.md (CQA),
  authored by /root/radial_physical_entropy;
  Git blob 195da69bd35334867e299292860ce1661d948961;
  SHA256 08d49c93e941bd38e0a98cfb20ed93b0de2a0321d956deef28e379a4d213ad46.

**Verdict: NO_GAP_FOUND, both sources unchanged.**

The selected full negative potential diverges logarithmically, while
the stated shape energy, moments, global pair logarithm, every fixed
global marginal Lq norm with q<2, positive entropy, and every fixed
global pair inverse moment of order p<1 remain bounded. This refutes
the proposed instantaneous interpolation using those quantities.
It does not establish actual-time persistence, a time-integrated
obstruction, or a counterexample to the kinetic regularity target.

The following exact dependencies were used:

- FQM, full_quadrant_modulation_obstruction_20261025c.md,
  blob c06e123821e13fa1051da9ded0e75957f1f62033,
  SHA256 d9ea8ece086f39ba223d3e5b74c543d58e1a284b3b87aa2c2ca004bff0d0766a.
- FQB, full_quadrant_bounded_jump_identity_20261025c.md,
  blob 9552b824b4a5c422805a48ca14a639daa302af6c,
  SHA256 28c35e17b4fc26a7a8202bd195427cde969b734a1394624ccb0c06e41645681b.
- GPL, global_pair_log_time_budget_20261025c.md,
  blob 56328226fa46f8b0c2745e118816623f22635575,
  SHA256 ca1e48e4cab264ff1857fe6fb723cf2b6b836fca1f997bac9a7e0d5cd5b4f22a.

FQM's complete construction and shape estimate were reread. FQB's
physical potential and Fourier conventions were checked against its
previous independent audit. GPL's complete source was reread to verify
the precise static inequality being refuted. The existing independent
CQA audit by /root/phase_selection/audit_pas, blob
53b7d990daf1aefc0c609671f242a9363d85ed51, was also read. That earlier
audit certified the marginal calculation but explicitly left CQG2
and CQG4 to separate review; those steps are reconstructed below.
No source, existing audit, shared index, or checkpoint was edited.
No numerical probe is used as proof.

## 1. Exact field and normalization

The scope inherited from FQM/FQB is one velocity dimension and
0<sigma<1, on the spatial mass circle of length 2pi. Spatial Fourier
coefficients have normalization 1/(2pi); the velocity transform uses
exp(-i xi v). The periodic Hilbert multiplier is -i sign(n), hence

    (H F)(a) = PV integral (1/(2pi)) cot((a-c)/2) F(c) dc.

The full physical potential is

    U(a,v) = L_a(v)/pi + H_a F_a(v),
    L_a(v) = -integral log|v-w| rho_a(w)dw.

In particular no spatial zero mode has been removed from L.

Keep FQM's fixed smooth f,B,g, with g an even probability bump in
(-1/10,1/10). Write f_N(a)=f(Na), with positive minimum f_min and
a nonempty open interval J on which f=f_min. The internal weights are

    p_0=f_N,       p_+=(1-f_N-B)/2,       p_-=(1-f_N+B)/2.

They are uniformly positive, sum to one, and the internal centers
B+c_j, c_j=-1,0,1, have weighted mean B+p_+-p_-=0.
The even bump also has mean zero.

Let V(a)=2+cos a, r=N^(-kappa), and epsilon=r/N, with
1/(1+sigma)<kappa<1. CQG uses two translates of the SAME internal
posterior, at V and -V, with weight one half each. Thus its row
mean is exactly zero and its Fourier transform is exactly

    R_N(a,xi) = cos(xi V(a)) P_N(a,r xi).

There is no reflection of the internal B profile in the second
translate; the displayed six centers are precisely
plus_or_minus V+r(B+c_j). Mass is one in every row. All velocities
lie in a fixed bounded interval, and all fixed positive moments
are therefore uniformly bounded.

## 2. Local logarithm and separation of the negative translate

Choose I with closure strictly inside (0,pi). There exist fixed d,c>0
such that V'<-c on the d-neighborhood of I. For all sufficiently large
N the same holds, with a smaller c, for

    C_r(a)=V(a)+r B(a).

Its derivative and higher fixed derivatives are uniformly bounded.
At an observer v=C_r(a)+epsilon z, a in I and z in supp g, the
same-positive-cluster log convolution is exactly one half of

    log(1/r) + L_(pi_N,a)(B(a)+z/N).

The self branch contributes f_N log N plus a bounded convolution
of g with -log|z-y|. The two side branches are a fixed internal
distance away, giving bounded internal logarithmic terms. Therefore
this positive-cluster contribution is

    (1/2)[kappa+f_N(a)]log N + O(1).

The uniform boundedness of the bump logarithm follows directly from
boundedness of g, its fixed compact support, and integrability of
|log|z-y|| near y=z, uniformly over the compact z range.

Since V>=1, the whole negative translate stays a fixed distance below
these observer velocities for all sufficiently large N. Its log
interaction is uniformly bounded. Its CDF at this observer velocity
equals one for EVERY spatial c, so its Hilbert transform is exactly
zero. The remaining Hilbert calculation is thus the positive-cluster
CDF, subsequently multiplied by one half.

## 3. Four cutoffs and all local Hilbert errors

Put c=a+y. The periodic Hilbert kernel is

    (1/(2pi))cot(-y/2) = -1/(pi y)+O(y)

uniformly on |y|<=d. Since the CDF lies between zero and one, the
O(y) kernel contributes a bounded error. The contribution from
|y|>=d is also bounded by the integrable absolute kernel there,
regardless of rapid oscillation or other crossings.

Let G be the CDF of g. The central branch is

    f(N(a+y)) G((C_r(a)-C_r(a+y))/epsilon + z).

Fix a sufficiently large K and a sufficiently small c_0>0,
independent of N. Monotonicity of C_r and the compact g,z ranges give
G=1 for y>=K epsilon and G=0 for y<=-K epsilon within the local
interval. On |y|<=K epsilon, rescale y=epsilon t. The CDF derivative
in t is uniformly bounded. The weight derivative in t is bounded by
C N epsilon=C r. Subtracting the value at t=0 in the principal value
integral therefore gives an O(1) contribution, uniformly in a,z,N.

On K epsilon<=y<=1/N, the mean value theorem gives

    |f(N(a+y))-f(Na)| <= C N y.

Its error after division by y integrates to O(1). The central
contribution on this annulus is consequently

    -f_N(a) log((1/N)/(K epsilon))/pi + O(1)
       = -kappa f_N(a)log N/pi + O(1).

For the next annulus 1/N<=y<=c_0 r, write f=bar f+f_0.
A fixed periodic primitive F_0 of the zero-mean f_0 is bounded.
After t=Ny, integration by parts gives the uniform estimate

    |integral_A^B f_0(theta+t) dt/t|
       <= C ||F_0||_infinity/A,       1<=A<=B.

Thus the oscillatory error is O(1), while the mean contributes

    -(1-kappa)bar f log N/pi + O(1).

These annuli are ordered for all sufficiently large N because
epsilon<<1/N<<r. The constants K,c_0 only change bounded logarithmic
remainders.

On the entire symmetric interval |y|<=c_0 r, take c_0 small enough
that the lower side-branch CDF is identically one and the upper
side-branch CDF is identically zero. This is possible because their
velocity separation is r and |C_r(a+y)-C_r(a)|<=C|y|. The only
side-branch contribution there is the symmetric principal value of
p_-(a+y). Its constant part cancels. Its B part is bounded by the
fixed Lipschitz norm of B. For the rapidly oscillating part,

    PV integral_(-A)^A f(theta+Ny) dy/y
       = integral_0^(NA) [f(theta+t)-f(theta-t)] dt/t.

For t<=1 use the bounded derivative of f; for t>=1 use the bounded
periodic primitive on each term after subtracting bar f. Both bounds
are uniform in theta and NA. Thus the entire local side-branch
contribution is O(1); it creates no additional logarithmic term.

Choose a sufficiently large fixed C_0. On the intervening annuli
c_0 r<=|y|<=C_0 r, absolute kernel integration costs only
C log(C_0/c_0), independently of N. For C_0 r<=|y|<=d,
monotonicity of C_r ensures that ALL positive-cluster branches lie
below the observer on the positive y side and above it on the negative
side. Their weights sum exactly to one. This last local contribution is

    -log(d/(C_0 r))/pi
       = -kappa log N/pi + O(1).

Combining all regions, the positive-cluster Hilbert term BEFORE its
one-half mixture factor is exactly

    -[kappa f_N+(1-kappa)bar f+kappa]log N/pi + O(1).

Together with the logarithm from Section 2 this gives

    U(a,C_r(a)+epsilon z)
       = (1-kappa)[f_N(a)-bar f]log N/(2pi) + O(1),

uniformly in a in I and z in supp g. This is CQG2.1 with its exact
sign and normalization. Neither B nor V must be affine; the monotone
center comparison and bounded derivatives suffice.

## 4. Divergence of the selected negative part

On E_N={a in I: Na mod 2pi lies in J}, f_N=f_min, so the preceding
coefficient is -(1-kappa)D/(2pi), D=bar f-f_min>0. Elementary periodic
averaging gives

    |E_N| -> |I||J|/(2pi) > 0.

The positive central branch has row mass f_min/2. Integrating only
that branch already gives c log N-C with c>0. For example any c
strictly below

    f_min (1-kappa)D |I||J|/(8 pi^2)

works for all sufficiently large N. No negative-potential assertion
about the other mirror is needed. This also explains why CQG needs
only D>0, whereas the globally shrinking FQM construction required
the stronger duty-cycle contrast.

## 5. Uniform global marginal estimates, including the addendum

For each of the six maps

    F_(N,j,sign)(a)=sign V(a)+r[B(a)+c_j],

choose fixed small neighborhoods of 0 and pi. On them F'' has fixed
sign and magnitude bounded below, uniformly for small r. F' has
opposite signs at the two endpoints of either neighborhood, hence
there is exactly one critical point in each. Off those neighborhoods
|F'| is bounded below. Rapid oscillation occurs only in branch weights,
not in these center maps.

Near a critical point a_*,

    |F'(a)| is comparable to |a-a_*|,
    |F(a)-F(a_*)| is comparable to |a-a_*|^2,

with uniform constants. The finite-branch change-of-variables formula
therefore bounds the unweighted pushforward density by a bounded term
plus a fixed number of translated one-sided square-root singularities.
All image intervals are uniformly bounded. This proves both

    sup_v measure{a: |F(a)-v|<delta} <= C sqrt(delta),
    ||density(F_*da)||_Lq <= C_q,       1<=q<2.

Critical values for different maps need not be separated: estimate
each map first, then sum six bounds.

Every actual branch weight is nonnegative and at most one, so its
weighted center measure is dominated by this unweighted measure.
The branch velocity distribution is its convolution with the
nonnegative probability bump epsilon^(-1)g(v/epsilon).
Convolution preserves the small-ball bound and contracts every
Lq norm for q>=1. Summing the six branches, with the exact factors
1/2 and 1/(2pi), proves for the true smooth global probability density

    sup_v rho_bar((v-delta,v+delta)) <= C sqrt(delta),
    ||rho_bar||_Lq <= C_q,             1<=q<2.

The first bound gives the CQG pair logarithm and inverse powers p<1/2
by layer cake. For instance the pair small-ball probability is at
most C sqrt(delta), and the relevant integrals are
integral_0^1 delta^(-1/2)d delta and
integral_0^1 delta^(-p-1/2)d delta, respectively.
The large-distance inverse contribution is at most one.

For the stronger CQA statement, the difference density
h=rho_bar*check(rho_bar) satisfies, for every finite ell>1,

    ||h||_Lell <= ||rho_bar||_Lq^2 <= C_ell,
    q=2ell/(ell+1),       1+1/ell=2/q.

Given any fixed 0<p<1, choose ell>1/(1-p), equivalently p ell'<1.
Holder on |z|<1 gives

    integral_(|z|<1) |z|^(-p)h(z)dz
       <= [2/(1-p ell')]^(1/ell') ||h||_Lell.

Outside that interval use the probability mass one. This proves
uniform pair inverse moments for every fixed p<1. A fixed q>1 also
gives uniform positive global entropy by
z log_+z <= C_q z^q.

At each finite N the global density is smooth, compactly supported,
and nonzero. Its autocorrelation is continuous and
h(0)=||rho_bar||_2^2>0. Therefore the inverse pair moment is infinite
for every p>=1. This verifies the claimed endpoint distinction
without asserting any uniform L2 bound.

## 6. The full favorable shape estimate

For the periodic H^(1/2) seminorm, the difference-quotient formula
gives, whenever |A|,|B|<=1,

    seminorm(AB)^2 <= 2 seminorm(A)^2+2 seminorm(B)^2.

Apply this to A=cos(xi V) and B=P_N(a,r xi). For |xi|<=1,
both ||A-1||_2 and ||A'||_2 are O(xi^2); Fourier interpolation
therefore bounds its seminorm squared by C|xi|^4. For |xi|>=1,
||A||_2 is bounded and ||A'||_2<=C|xi|, giving C|xi|.
Its integral against |xi|^(-2-sigma) is finite: near zero the
power is 2-sigma, and at infinity it is -1-sigma.

For clarity, FQM bounds the FULL internal seminorm, not only its
quadrant-selected portion. Its exact internal transform is

    P_N = g_hat(xi/N) exp(-i xi B)
                  [f_N+(1-f_N)cos xi+i B sin xi].

Mass and mean cancellation give
||P_N-1||_2<=C xi^2 and ||partial_a P_N||_2<=C N xi^2 for |xi|<=1.
For |xi|>=1 the corresponding bounds are C and C(N+|xi|).
Fourier Cauchy--Schwarz thus yields

    sum_n |n||P_(N,n)(xi)|^2
       <= C N |xi|^4                 for |xi|<=1,
       <= C(N+|xi|)                  for |xi|>=1.

Integration against |xi|^(-2-sigma) is at most C_sigma N.
Changing variables eta=r xi gives exactly the factor r^(1+sigma)
for the internally rescaled term. Finally the quadrant bracket
1-sign(n)sign(xi) is between zero and two. Consequently

    D_sigma(rho_N) <= C+C r^(1+sigma)N
                   = C+C N^(1-kappa(1+sigma)) <= C.

This argument retains both velocity-frequency endpoints and the
nonzero spatial modes. The mirror-center term has bounded, generally
nonvanishing cost; the statement requires bounded shape energy,
not its convergence to zero.

## 7. Exact obstruction and remaining limitation

All constants above are uniform as the integer N tends to infinity,
with fixed profiles, I, kappa, and sigma. For the addendum they may
depend on the chosen q<2 or p<1; no uniformity at those endpoints
is asserted. Any finite collection of such fixed global quantities
is simultaneously bounded.

The left side of GPL4.1 grows at least c log N, while row mass,
moments, D_sigma, and the global pair logarithm remain bounded.
Adding the stated global marginal norms, entropy, or any finite list
of subcritical pair inverse moments leaves this contradiction intact.
The construction therefore disproves precisely that type of
instantaneous functional interpolation on the smooth centered class.

The family has no uniform derivative bound, and none is a hypothesis
of that proposed interpolation. No persistence or repeated regeneration
under one admissible coefficient rule has been established. The positive
actual-law global time budgets GPL1--3 are unaffected. This audit does
not convert the snapshot construction into a time-integrated negative
result, a phase-area failure, or a kinetic Holder counterexample.
No repair is required for either frozen source.
