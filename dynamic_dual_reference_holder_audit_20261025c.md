# Independent audit: bounded dynamic dual references

Date: 2026-10-25. Reviewer: `/root/phase_selection/audit_pas`.

## Frozen sources, provenance, and verdict

The complete initial source `dynamic_dual_reference_holder_20261025c.md`
was reviewed at Git blob `18557072390887868335920774c78ab802ad84bc`.
The final source, after the nonautonomous-propagator clarification in
DDR7, is frozen at `95d6f4aa7ebf31ce45ea90c4d1c8ad4ab82d9638`.
Both hashes were verified from local bytes. The earlier PEG/MPG and
BAH dependencies have complete independent audits by this reviewer;
their proof interfaces were checked again against the new hypotheses.

For the final scope obstruction, the reviewer retrieved and read the
complete `fixed_initial_forward_concentration_20261025b.md` at pinned
repository ref `d6bad21`, returned blob
`250b9711a583fab99f4065d3afe7f30d28383f69`. In particular the autonomicity,
velocity-only dependence, fixed initial seed, and explicit finite-shell
construction were checked directly rather than inferred from a summary.

This review independently reconstructs the finite-cutoff equation,
signed physical-time identities, uniform negative-Sobolev estimate,
new averaging exponent, weak-envelope limit, classical comparison, and
the precise obstruction scope. No source or shared checkpoint was
edited by the reviewer.

**Verdict: NO_GAP_FOUND for the final conditional Holder criterion.**
The uniformly bounded positive backward dual-reference premise is a
substantial extra hypothesis. The proof does not infer that premise
from stable comparability, and its repaired final section correctly
explains why a uniform full-class premise is unavailable. The original
unrestricted target remains unresolved.

## 1. Finite-cutoff operators and actual L2 evolution

For fixed delta, the row rate and the column rate of the gain kernel
1_(|v'-v|>delta)K(t,x,v,v'-v) are both bounded by
C Lambda delta^(-sigma). The column estimate uses the same pointwise
upper bound at each base v; it does not require transpose balance.
Schur's estimate gives a bounded L2 gain operator, and the loss is
bounded multiplication. The corresponding L1 and L-infinity bounds
also follow from these row and column integrals.

Free transport is an isometry on all these spaces. Conjugating by it
therefore gives a strongly measurable bounded operator coefficient
on L2, with a bound that may depend on delta. Picard/Volterra iteration
for the integral equation gives the unique continuous L2 solution
for L2 time source and initial datum. The gain is positive and the
loss rate is bounded; the loss integrating factor and Volterra series
give positivity and comparison. This step involves no rough-weight
variational construction and needs no uniform-in-delta operator norm.

The finite-cutoff adjoint maps L-infinity to L-infinity with the same
rate bound. Thus Tq_delta is bounded for fixed delta, and the free-flow
representative of q_delta is Lipschitz in time with values in bounded
multiplication operators on L2. Its bounds 1<=q_delta<=kappa hold for
that representative at the relevant endpoint times. The L2 solution
in free-flow variables is H1 in time, so the ordinary product chain
with this bounded Lipschitz multiplier is justified.

## 2. Exact physical-time weighted energy cancellation

The two equations imply, after integration over phase space,

    d_t integral q F²
       =-integral (L_delta^*q)F²
                    +2integral qF(L_delta F+H).

Velocity duality converts the first term to -integral q L_delta(F²).
The finite-jump product identity

    L_delta(F²)=2F L_delta F+Gamma_delta(F)

then gives exactly DDR2.2, with no remainder involving Tq or the
transpose defect. The sign Tq=-L_delta^*q is essential. All terms
are finite at fixed cutoff because F² is L1, q is bounded, and the
gain/loss operators are bounded on the appropriate spaces. Bounded
approximation and L2 passage give the identity for the constructed
solutions.

One may perform the time derivative in free-flow coordinates, so no
global integrability of vF or a spatial boundary-flux assumption is
hidden. The velocity product identity is evaluated in physical
coordinates at each time, which preserves the total integral.

Young and Gronwall use only q between 1 and kappa and the interval
length, not the cutoff-dependent size of Tq. The lower stable bound
in Gamma yields the truncated H^s seminorm in DDR2.3, uniformly in
delta. The inhomogeneous L2 part is supplied by the time-supremum
energy estimate. No sector bound for qL is claimed or needed.

## 3. The signed source identity and the H^(-2) estimate

At fixed cutoff, g=qF satisfies Tg=qL_delta F-F L_delta^*q+qH.
For a compact smooth test phi, velocity adjointness and the jump product
identity give

    <Tg,phi>
      =integral q[phi L_delta F-L_delta(Fphi)+Hphi]
      =-integral qF L_delta phi
           -integral q Gamma_delta(F,phi)+integral qHphi.

Both minus signs are correct. This is a signed cancellation in the
physical-time equation, not an estimate of the absolute transpose
defect. Taking absolute values only after this identity is what
removes the otherwise cutoff-divergent defect.

Increment evenness writes L_delta phi as one half its symmetric
second increment integral. For fixed w, multiplication by K is bounded
by Lambda|w|^(-d-sigma); therefore Minkowski gives

    ||L_delta phi||_2
      <=C Lambda[||D_v² phi||_2 integral_0^1 r^(1-sigma)dr
                         +||phi||_2 integral_1^infinity r^(-1-sigma)dr].

This proves the uniform H^2-to-L2 outgoing estimate, even though K
depends measurably on the base velocity. No differentiation of K or
transpose cancellation is involved.

The mixed jump term is bounded by Cauchy--Schwarz in the positive
measure q(v)K(v,w)dv dw. Its first factor is the weighted energy of F;
its second is bounded by C||phi||_(H^s), and hence by C||phi||_(H^2).
The other two terms are bounded by C||F||_2||phi||_(H^2) and
C||H||_2||phi||_2. Apply these estimates at each (t,x) and integrate
their squared coefficient bounds. This proves DDR3.3 in the Bochner
space L2_(t,x)H_v^(-2), uniformly in the cutoff. The order -2 is a
valid finite negative order; it is not incorrectly identified with -s.

## 4. Averaging with negative order two

At |xi|>=1 put A=|xi|^(2/3) and
R=phi(v)/(A+i(tau+v dot xi)). Slicing along xi gives
||R||_2<=C_phi(A|xi|)^(-1/2), so the A g term gains

    A||R||_2<=C_phi|xi|^(-1/6).

Differentiating the denominator twice gives the largest H^2 term.
Its squared denominator integral is proportional to
A^(-5)|xi|^(-1), while its numerator has |xi|^4. Thus

    ||R||_(H^2)<=C_phi|xi|^(3/2)A^(-5/2)
                      =C_phi|xi|^(-1/6).

Terms where derivatives hit phi, or only one derivative hits the
denominator, are smaller for |xi|>=1 and A<=|xi|. The constant is
controlled by the C2 and L2 norms of phi on a fixed-radius velocity
support and is independent of the center of that support.

For each L2 endpoint vector, integration in tau gives the exact factor
pi/A times ||phi||_2² as in CIW/MPG. It allows spatial exponent 1/3,
stronger than the needed beta=1/6. Low spatial frequencies use the
ordinary L2 moment estimate. Hence the claimed L2_t H_x^(1/6)
moment gain follows from the zero-extended equation with its L2
endpoint atoms.

The velocity mollifier costs epsilon^(-d-2) in C2. Spatial/velocity
Sobolev interpolation with the L-infinity_t L2 bound consequently gives
p0=2+1/(3d), with the mollified norm at most C epsilon^(-(d+2))N.
The approximation of F still uses its own H^s energy, with error
C epsilon^s N, and positivity gives S_epsilon F<=S_epsilon g.
The same level-set optimization as PEG yields exactly the strict
range in DDR4.2. It is positive for every s>0, including s<1/6;
no relation between s and the moment exponent is required.

This proof is homogeneous and local only in velocity, as stated.
It works directly from the zero-extended equation with bounded L2
endpoint atoms; it does not require an additional trace theorem for
the limiting g before using that equation.

## 5. Cutoff limits preserve the positive envelope

The uniform energy gives weak-star L-infinity_t L2 and weak L2 limits
of F_delta and g_delta. For a fixed eta>0, the increment map restricted
to |w|>eta is bounded from L2 to the corresponding weighted increment
L2 space. Once delta<eta, weak lower semicontinuity bounds that
truncated energy of the limit. Monotone convergence as eta decreases
to zero gives the full H^s energy of F. Uniform H^s control of the
individual cutoff solutions was not assumed.

The inequalities 0<=F_delta<=g_delta pass through the weakly closed
positive cone. There is no multiplication of two weak limits and no
claim that g equals a chosen limiting q times F. The positive-envelope
lemma requires only the surviving order relation and the controlled
equation for g.

The sources Tg_delta are uniformly bounded in L2 H^(-2), so a weak
subsequence passes to the distributional source Tg. Extend g_delta
by zero and simultaneously extract weak L2 subsequences of its two
bounded endpoint values. Passing the distributional identity then
retains exactly those endpoint atoms and the limiting ordinary source.
An L2-bounded source cannot add an unrecorded endpoint Dirac mass.
This supplies every input of DDR4 for the weak limit.

## 6. Classical comparison and the order of limits

The smooth convex beta_epsilon can be chosen to vanish on
(-infinity,epsilon], have derivative between zero and one, and increase
to the positive part as epsilon decreases to zero. Its vanishing
produces a compact collar in which G_epsilon is zero. Thus for fixed
epsilon it is globally C2 in velocity after zero extension, with
finite compactly supported derivatives, even though the eventual
positive part is nonsmooth.

In the De Giorgi iteration the preliminary bounded subsolution may
itself be a positive part of a classical function. This causes no
new difficulty: G_epsilon can be nonzero only where u>epsilon,
because phi<=1. Its support therefore avoids the nonsmooth zero
level of that preliminary truncation, and the same compact classical
regularity applies. Convexity and positivity supply the subsolution
inequality on that region; elsewhere G_epsilon=0 and its nonlocal
generator is nonnegative.

The outgoing convexity computation gives DDR6.1 with the geometric
cutoff constant and support indicator. For fixed epsilon, evenness
and the bounded Hessian give

    |(L-L_delta)G_epsilon|
        <=C delta^(2-sigma)||D_v²G_epsilon||_infinity.

The difference vanishes outside a delta enlargement of the compact
velocity support and the original compact spatial support. Thus its
global L2 norm tends to zero as the microscopic cutoff tends to zero.
Only this limit is taken at this stage; no estimate uniform in the
convex-smoothing parameter is needed.

The finite-cutoff ODE has positive comparison with source H0+R and
the same initial value. Hence F_(n,epsilon)>=G_epsilon. The uniform
energy, weak-envelope passage, and DDR4 give the homogeneous local
Lp bound after n tends to infinity. Finally Fatou as epsilon decreases
to zero yields the identical bound for the nonsmooth truncation G,
with initial datum bounded by G(a). This order of limits is valid and
avoids using a cutoff error bound for the nonsmooth positive part.

The result is precisely the analytic input of the already audited BAH
iteration. The outgoing barrier uses the original even stable kernel,
with its previously repaired parameters and horizon. The finite-cutoff
operators here are only tools for constructing the comparison envelope.
Compact-cylinder localization, essential norms, propagation, and the
Euclidean Holder conversion remain within the audited BAH interface.

## 7. Scaling and the repaired obstruction scope

Under a kinetic/Galilean change of variables with velocity factor r,
the cutoffs become delta_n/r in the rescaled velocity coordinates.
Both Tq and the velocity adjoint acquire the same factor r^sigma,
and q retains its bounds. Thus the dual-reference property is closed
under the restrictions and rescalings used in the local proof.

For a finite cutoff, duality is valid between the initial-value
function evolution U_delta(t,a) for A(t)=L_delta(t)-v dot grad_x and
the backward reference. It gives

    U_delta(t,a)^*q_delta(t)=q_delta(a),
    U_delta(t,a)^*1<=kappa.

The initial wording treated this adjoint as the chronological
forward-density evolution for a general time-dependent coefficient
schedule. That identification is not generally correct: taking an
adjoint reverses the order of the noncommuting time factors. The
repaired source explicitly separates these operators and restricts
the concentration obstruction to the autonomous FIC kernels.

Those FIC kernels are indeed autonomous and depend only on velocity.
Then U_delta is a genuine semigroup with function generator
L_delta-v dot grad_x, and its transpose is the associated actual
forward-density semigroup. Spatial reflection changes FIC's transport
+v into -v, preserving Lebesgue norms and the concentration statement
and merely reflecting its one fixed smooth initial spatial seed.

For each fixed member of FIC's finite-shell family, sufficiently small
cutoffs remove only part of its additive constant small-jump baseline.
The removed compensated process has quadratic-variation rate
O(delta^(2-sigma)), hence vanishes uniformly in probability on a fixed
time interval. The remaining finitely many proposal updates have smooth
velocity-dependent acceptance coefficients for that fixed family member.
Coupling their proposal times, increments, and uniforms shows convergence
of their accepted histories as the additive cutoff error tends to zero.
This gives the stated convergence of the finite-cutoff evolutions to
the explicit full evolution, with its spatial integral as well.

If kappa were uniform over the original ellipticity class, the displayed
dual bound would give a uniform L-infinity density bound for each
reflected fixed smooth seed at every cutoff. Domination by that multiple
of Lebesgue measure passes to the limiting laws. Taking the FIC family
index to infinity would then contradict its fixed positive mass on
shrinking compact full-phase sets. The order here is cutoff limit first
for each fixed finite-shell kernel, then the family limit. No uniform
cutoff approximation rate over that family is needed.

This establishes the precise failure of a structural full-class dual-
reference premise, while leaving the conditional theorem intact. It is
not a backward-solution counterexample and does not rule out a weaker,
solution-specific reference or a projected occupation mechanism.
