# A bounded dynamic dual reference pays the signed transpose defect

Date: 2026-10-25. Author: `/root/radial_physical_entropy`.
Status: complete conditional Holder criterion; independent review requested.

The cancellation below is in physical time and does not require instantaneous
transpose balance, an instantaneous invariant weight, or a bound for Tq.
Its additional uniformly bounded dual-reference premise is substantial and
is not asserted for the full target class.

## DDR1. Precise additional premise

Use the exact target, sigma=2s in (0,2), with a global phase-space extension
of its increment-even stable kernel as in BAH/TRW. For delta>0 put

    L_delta f(v)=integral_(|w|>delta)
                       [f(v+w)-f(v)]K(t,x,v,w)dw.

Assume there is a sequence delta_n down to zero and distributional functions
q_n on (0,1) x R_x^d x R_v^d such that

    1<=q_n<=kappa,
    Tq_n= -L_(delta_n)^* q_n.                           (DDR1.1)

Here the adjoint is in velocity with Lebesgue measure, while T is the
original kinetic transport. No terminal value is prescribed. The bounds
and the equation hold globally in phase space; all constants are uniform
in n. The conclusion is the exact target-shaped interior Holder estimate,
with constants depending additionally on kappa.

The minus sign is essential. These are backward dual reference densities
for the forward-in-time equation TF=L_delta F. They are not the forward
occupation densities of that same equation and are not instantaneous
solutions of L_delta^*q=0. The property is preserved by restriction of the
time interval and by kinetic/Galilean rescaling; the cutoff sequence scales
by the same velocity factor.

## DDR2. Finite-cutoff evolution needs no rough-weight existence theorem

For fixed delta, both row and column integrals of the truncated kernel are
at most C Lambda delta^(-sigma). Schur's estimate therefore bounds L_delta
on L2 globally in (x,v); its gain and loss parts are also bounded on L1
and L-infinity. Free transport is an isometry on these spaces.

In free-flow coordinates, the equation

    T F_delta=L_delta F_delta+H_delta,
    F_delta(a)=F_a>=0, H_delta>=0                     (DDR2.1)

is an ODE in L2 with measurable uniformly bounded operator coefficient.
The integral equation and its convergent Volterra series give a unique
L2 solution, continuous in time. The gain-loss integrating-factor formula
proves positivity and comparison. The bounds used for this existence step
may depend on delta.

For the same fixed cutoff, L_delta^*q_delta is bounded in L-infinity by
C delta^(-sigma)kappa. Thus q_delta is Lipschitz along free transport,
with a cutoff-dependent constant. The ordinary L2 product chain is valid
for q_delta F_delta^2. Its exact energy identity is

    d_t integral q_delta F_delta^2
       +integral q_delta Gamma_delta(F_delta)
          =2 integral q_delta H_delta F_delta.          (DDR2.2)

Indeed the derivative of q contributes -integral q_delta L_delta(F^2),
which cancels the transpose-defect term, since
L_delta(F^2)=2F L_delta F+Gamma_delta(F). All integrals are finite at a
fixed cutoff, first by bounded approximation and then in L2. This argument
does not use a sector bound for q_delta L_delta.

Gronwall on a time interval of length at most one, q_delta>=1, and the
stable lower bound yield uniformly in delta

    sup_t||F_delta(t)||_2^2
      +integral dt dx dv integral_(|w|>delta)
          |F_delta(t,x,v+w)-F_delta(t,x,v)|^2 nu(dw)
       <=C_kappa[||F_a||_2^2+||H_delta||_2^2].           (DDR2.3)

## DDR3. Exact signed source identity of finite velocity order

Set g_delta=q_delta F_delta. For a smooth compact phase test phi,
the two equations and the jump product identity give

    <Tg_delta,phi>
       =integral q_delta[phi L_delta F_delta
                                      -L_delta(F_delta phi)+H_delta phi]
       =-integral q_delta F_delta L_delta phi
          -integral q_delta Gamma_delta(F_delta,phi)
          +integral q_delta H_delta phi.                (DDR3.1)

This keeps the signed transpose defect until it cancels. Taking its
absolute value before the product identity would lose that cancellation.

For every increment-even upper-stable kernel, uniformly in delta,

    ||L_delta phi||_2<=C Lambda ||phi||_(H_v^2).         (DDR3.2)

To see this, use the symmetric second increment. For |w|<=1 its L2 norm
is at most |w|^2||D_v^2 phi||_2; for |w|>1 it is at most 4||phi||_2.
Minkowski and the two finite stable integrals prove DDR3.2, with no
derivative of K. The mixed Gamma term in DDR3.1 is bounded by

    [integral q_delta Gamma_delta(F_delta)]^(1/2)
                       [integral q_delta Gamma_delta(phi)]^(1/2),

and its second factor is at most C||phi||_(H_v^s). Applying these estimates
at each (t,x), and then integrating, proves

    ||Tg_delta||_(L2_(t,x) H_v^(-2))
       <=C[||F_delta||_2
          +||Gamma_delta(F_delta)^(1/2)||_2+||H_delta||_2]. (DDR3.3)

The order -2 is intentional. Positive-envelope averaging needs a finite
negative velocity order, not necessarily the energy-dual order -s.

## DDR4. Positive-envelope gain with an H_v^(-2) source

Here is the precise variant of PEG used below. Suppose 0<=F<=g,
F in L2_(t,x)H_v^s, g in L-infinity_tL2, Tg in L2_(t,x)H_v^(-2), and g
has L2 weak endpoint traces. Put N equal to the sum of these norms and
the trace norms. Then

    ||F||_(Lp(I x R_x^d x B_R))<=C_R N                 (DDR4.1)

for some p>2 depending only on d,s. Explicit choices are

    beta=1/6,  p0=2+1/(3d),  m=d+2,
    2<p<2+2s(p0-2)/(m p0+2s).                          (DDR4.2)

For completeness, extend g by zero in time. For |xi|>=1 take
A=|xi|^(2/3) and R(v)=phi(v)/(A+i(tau+v dot xi)), with phi smooth compact.
The averaged resolvent equation has a g term bounded by
C(A/|xi|)^(1/2)||g_hat||_2. Direct differentiation of R through order two
and integration in the velocity component parallel to xi give

    ||R||_(H_v^2)<=C_phi |xi|^(3/2) A^(-5/2).

Both terms therefore gain |xi|^(-1/6). The endpoint source has stronger
decay: integrating tau first gives
integral ||R||_2^2 dtau=(pi/A)||phi||_2^2, as in MPG2, hence exponent 1/3.
Thus velocity moments gain L2_t H_x^(1/6). The mollifier C2 norm costs
epsilon^(-d-2), and the rest of PEG2--3 is unchanged: use positivity
S_epsilon F<=S_epsilon g and the energy approximation error epsilon^s.
This proves DDR4.1--2, including homogeneity and the stated local velocity
restriction. The same proof applies if the zero-extended equation is known
with explicit L2 endpoint atoms; a separate prior trace theorem is not
needed in that formulation.

## DDR5. Weak limits need not identify a product qF

For solutions DDR2.1 with uniformly bounded data, extract weak limits
F_delta to F and g_delta to g in L2, with weak-* L-infinity_tL2 bounds.
For each fixed eta>0, the energy with |w|>eta is lower semicontinuous once
delta<eta. Letting eta decrease to zero in DDR2.3 gives F in L2 H_v^s.

The inequalities 0<=F_delta<=g_delta survive weak convergence, since the
positive cone of L2 is weakly closed. Hence 0<=F<=g. There is no need to
identify g as a product with a weak limit of the varying q_delta.

The source bound DDR3.3 passes weakly to Tg in L2 H_v^(-2). Endpoint atoms
can be passed simultaneously: extend each g_delta by zero, select its two
bounded L2 endpoint values weakly, and pass the distributional equation.
The resulting zero-extended equation has exactly those endpoint atoms and
the limiting L2 source. DDR4 consequently gives the homogeneous Lp gain
for F, uniformly in the cutoff sequence.

## DDR6. Comparing with the original classical truncation

To avoid applying a deleted-small-jump operator to a nonsmooth positive part,
start with smooth convex truncations

    G_epsilon=beta_epsilon(u+phi-1),

where u is the normalized BAH comparison solution, 0<=u<=1 with
source bounded by one, phi is the BAH cutoff, beta_epsilon is convex,
0<=beta_epsilon'<=1, vanishes on (-infinity,epsilon], and increases to the
positive part as epsilon decreases to zero. The cutoff and this vanishing
give compact classical support strictly inside the available cylinder.
The same outgoing convexity estimate as BAH4 gives

    (T-L)G_epsilon<=H0,
    H0=C delta_cut^(-2)1_(u+phi-1>0).                  (DDR6.1)

The symbol delta_cut here is only the fixed geometric cutoff width, not
the microscopic jump cutoff delta_n. For fixed epsilon, classical C2
regularity on the compact support gives

    R_(n,epsilon)=|(L-L_(delta_n))G_epsilon|,
    ||R_(n,epsilon)||_2 ->0.                           (DDR6.2)

The standard second-increment bound is C delta_n^(2-sigma) times a fixed
compact C2 bound; the small-jump difference is supported in a vanishing
velocity enlargement of the compact support. Exterior zero regions cause
no positive source difficulty, since there -L_delta G_epsilon<=0.

Solve DDR2.1 with initial G_epsilon(a) and source H0+R_(n,epsilon).
Comparison gives F_(n,epsilon)>=G_epsilon. DDR2--5 and weak closedness
give, after n tends to infinity,

    ||G_epsilon||_Lp^2
      <=C[||G_epsilon(a)||_2^2+||H0||_2^2].             (DDR6.3)

Finally let epsilon decrease to zero. Fatou and G_epsilon(a)<=G(a) give
the identical estimate for G=(u+phi-1)_+. No uniform bound for the C2 norm
of the smoothing is used: the microscopic limit is taken first.

This is precisely the local homogeneous gain needed in BAH4's De Giorgi
recurrence. BAH5's corrected outgoing barriers and BAH6--7's propagation,
covering, essential-norm and Euclidean-Holder steps therefore establish
DDR1's conclusion. Those arguments use the original kernel; the truncated
operators here are approximation tools in the comparison construction.

## DDR7. Why this does not settle the full target

Uniform bounded dual references are stronger than the target assumptions.
At a finite cutoff, let U_delta(t,a) be the positive evolution for TF=L_delta F.
Duality with q_delta gives

    U_delta(t,a)^* q_delta(t)=q_delta(a).

Since q_delta(t)>=1 and q_delta(a)<=kappa, positivity implies

    U_delta(t,a)^*1<=kappa.                             (DDR7.1)

Thus the dual operator U_delta(t,a)^* sends a bounded nonnegative density
to one bounded by kappa times its initial L-infinity norm, uniformly in
this cutoff family. For time-dependent coefficients, this is the dual of
the left-time-ordered evolution; it is not automatically the chronological
forward-density propagator for the same coefficient schedule.

For the obstruction it suffices to use autonomous kernels. The baseline
`fixed_initial_forward_concentration_20261025b.md`, source blob
250b9711a583fab99f4065d3afe7f30d28383f69 at the pinned launch commit, was read
in full for this comparison. Its kernels are autonomous and velocity-only,
and FIC3--4 gives a single fixed smooth initial seed with nonuniformly
integrable later full phase densities. Here U_delta is the semigroup with
function generator L_delta-v dot grad_x. Its transpose is the actual
forward-density semigroup for that same generator. The transformation
x to -x converts FIC's process with spatial drift +v to this process with
spatial drift -v, preserving the concentration and all Lebesgue density
norms (and reflecting its one fixed smooth initial seed).

For these explicit additive-small-noise plus finite-shell laws, the
finite-cutoff evolutions converge to the original evolution. An assumed
uniform bound DDR7.1 would pass to the limit as domination by Lebesgue
measure. Hence a kappa depending only on the original ellipticity tuple
cannot be supplied for all those kernels.

DDR is a genuine signed physical-time cancellation criterion. It avoids
the requirement of instantaneous balance but replaces it with a uniformly
bounded dynamic dual reference. The full-class remaining problem cannot
be solved by silently asserting that premise; projected occupation or a
weaker source-specific reference mechanism is still necessary.
