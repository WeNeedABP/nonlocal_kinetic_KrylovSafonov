# A constant-upper reference Doob law with one source, reserve, and entropy ledger

Date: 2026-11-19. Author: `/root/adjoint_duality`.

Status: new auxiliary comparison candidate; independent audit requested.
It changes the actual auxiliary law explicitly. The transformed row is
generally asymmetric and its velocity drift is retained. The result
does not assert parameter closure or new small-contrast target coverage.

The bounded-positive-submartingale Doob construction itself is DBC31,
`research/2026-11-18-late-continuation/notes/root_bounded_common_doob_law_and_forward_entropy.md`,
blob `c0d1bd246570511502885160fdc1ba1c81bde8e1`, with independent audit
`48076fef6b1af61a1f5e0c1b47930e051668c79c`. I read both complete
files. The new input below is a quantitative submartingale inequality
under the CONSTANT upper stable reference, obtained directly from
the original Pucci source and upper semiconcavity.

## 1. Fixed-stage hypotheses and conventions

Work in forecast phase z=(Y,V), with c=T-t and actual jump
J_c w=(cw,w). Let 0<ell<=u and 0<sigma<2. Use

    P^-W=(1/2)int [ell(delta^2 W)_+-u(delta^2 W)_-]nu(dw),
    L_u W=(u/2)int delta^2 W nu(dw),
    nu(dw)=|w|^(-d-sigma)dw.                            (D1)

Assume that on a fixed finite interval [0,t0], W is continuous,
bounded with 0<=W<=M, globally Lipschitz in phase and time, and
upper semiconcave along the jump plane:

    delta^2_(J_c w) W<=2K(t)|w|^2.                    (D2)

Assume the legitimate original-contact source is, in distributions,

    partial_t W+P^-W<=S(t)-R,
    S>=0, R>=0, R in L1_loc,                         (D3)

with S and K^(sigma/2) integrable in time. Original receivers and
any actual contact-gap reserve are part of D3; it is not asserted
for an arbitrary semiconcave function.

For the native application, a FIXED positive forecast quadratic
metric has no metric-derivative charge. Its separate or union
inf-envelope has the original source, and W=min(U,M) is its declared
concave cap. On the low strip U<M the original receiving-gap reserve
is retained. The global guard supplies source validity. A growing
focal metric would add its genuine metric source; this note does
not erase that source or apply an integrability claim to a singular
K(t) outside the displayed hypothesis.

One may use the UNWIDENED interval [lambda,Lambda] when only the
original receiving-gap reserve is retained. At a true contact,
delta^2 U<=delta^2 g and P^-U<=L_(original contact row)U, so the
same original source and its full receiving gap imply D3. Widening
is needed for the additional absolute-curvature reserve used in
other notes, but is not required by the exponential estimate here.

## 2. Exact paired exponential defect, including its contrast factor

Fix kappa>0 and put h=exp(-kappa W). Let

    a=W(z+J_cw)-W(z), b=W(z-J_cw)-W(z),
    D=a+b, m=kappa D/2.

The contribution of a paired mark to
`L_u h/h+kappa P^-W` is

    Psi(a,b)=(u/2)(exp(-kappa a)+exp(-kappa b)-2)
                +(kappa/2)[ell D_+-u D_-].          (D4)

If D<=0, Jensen gives

    Psi>=u(exp(-m)-1+m)>=0.

If D>0, Jensen gives

    Psi>=f(m):=u(exp(-m)-1)+ell m.                   (D5)

Write Delta=u-ell and

    B_Delta=u-ell-ell log(u/ell)>=0.                 (D6)

The minimum of f on [0,infinity) occurs at log(u/ell) and equals
-B_Delta. Also exp(-m)>=1-m gives f(m)>=-Delta m. Therefore

    Psi(a,b)>=-min(Delta kappa K(t)|w|^2,B_Delta).   (D7)

The complete radial integral is

    int min(A|w|^2,B)nu(dw)
       =C_(d,sigma) A^(sigma/2)B^(1-sigma/2),
    C_(d,sigma)=|S^(d-1)|[1/(2-sigma)+1/sigma].       (D8)

Define, with zero understood when Delta=0,

    E_kappa(t)=C_(d,sigma)
       [Delta kappa K(t)]^(sigma/2) B_Delta^(1-sigma/2),
    a_kappa(t)=kappa S(t)+E_kappa(t),
    A_kappa(t)=int_0^t a_kappa(s)ds.                  (D9)

Combining D3--D8 and the decreasing exponential time chain gives

    (partial_t+L_u)h >= [kappa R-a_kappa(t)]h.        (D10)

The factor one half in D4 is the original generator normalization;
no second doubling is hidden in D8. All physical marks are present.

For Delta/u<=1/2, elementary Taylor bounds for
`delta+(1-delta)log(1-delta)` give

    c Delta^2/u<=B_Delta<=C Delta^2/u,

so the defect satisfies the sharp-order upper estimate

    E_kappa<=C (kappa K)^(sigma/2)
                  Delta^(2-sigma/2)u^(sigma/2-1).   (D11)

For arbitrary fixed contrast D6--D9 remain exact. The defect vanishes
when ell=u, as it should. This is a defect for the actual constant
upper reference, not a changed coefficient mass in a potential term.

## 3. Distributional-to-reference passage without a new selector

At a fixed classical stage use the coordinates (Y-cV,V) at each
time. The stated jump-plane semiconcavity gives a locally BV gradient
on every V fiber; uniform Lipschitz and semiconcavity bounds and
Fubini give an O(|w|^2) local L1 bound for its centered differences
in the actual J_c directions. Full-phase BV is not required. The
same directional bound holds for h because its smooth scalar
composition has bounded first and second derivatives on [0,M].
Thus the fractional operators in D4--D10 are locally L1, with
bounded outer tails. The pointwise almost-everywhere calculation
proves D10 distributionally.

Let P be the constant-u additive kinetic law from a fixed point z0.
Its positive-time marginals have densities. Smooth D10 by a fixed
nonnegative FULL forecast phase convolution; it commutes exactly
with L_u(t) and partial_t. Apply the time-AC Dynkin formula to
`exp(A_kappa)h_delta`, using the same finite-grid time approximation
as in the audited same-row source passage. Uniform convergence of h
and nonnegative Fatou for the source show, conditionally at every
bounded restart, that

    H_t:=exp(A_kappa(t))h(t,Z_t)

and

    H_t-int_0^t kappa R(s,Z_s)H_s ds

are submartingales. This works from a point entrance: occupation
absolute continuity is used only for positive times, and the source
passage is nonnegative Fatou. No actual row is reselected after
smoothing.

In particular

    E_P exp(-kappa W(t,Z_t))
                    >=exp[-kappa W(0,z0)-A_kappa(t)]. (D12)

This Laplace comparison alone already uses the constant-reference
hypoelliptic kernel. It requires no changed-law assertion.

## 4. A genuine bounded-likelihood changed law

Write the Doob--Meyer decomposition

    H_t=H_0+M_t+A_t,       A increasing, A_0=0.

The preceding submartingale statement gives the measure inequality

    dA_t>=kappa R(t,Z_t)H_t dt.                      (D13)

The compensator A is continuous: the reference jump compensator has
no time atoms, H is a continuous deterministic field evaluated on
the quasi-left-continuous reference process, and the predictable
compensator has no jump left over. Its martingale part has no
continuous martingale part. These are the same properties used in
DBC31; the reference Poisson filtration also gives them directly.

Since `exp(-kappa M)<=H_t<=exp(A_kappa(t0))`, set

    C_t=int_0^t dA_s/H_(s-),
    D_t=H_t exp(-C_t)/H_0.                           (D14)

Integration by parts gives `dD=exp(-C)dM/H_0`. Hence D is a positive
local martingale, and the deterministic bound

    D_t<=exp[A_kappa(t0)+kappa W(0,z0)]               (D15)

makes it a true bounded martingale with D0=1. Define the actual law
Q on this interval by dQ=D_t0 dP. It is a specified change of law,
not an identification with an old selected population.

At a physical jump its density multiplier is

    r(t,z,w)=h(t,z+J_cw)/h(t,z)
                         =exp[-kappa(W'-W)].         (D16)

Thus the actual jump multiplier is u r. In physical (X,V) coordinates,
the actual small-mark velocity drift relative to symmetric truncation
is

    b^h(t,z)=int_(|w|<=1) w u(r-1)nu(dw).            (D17)

It is absolutely integrable because r-1=O(|w|) at a fixed-stage
Lipschitz field. The kinetic path identity X'=V is unchanged under
the absolutely continuous change of law. The row u r is generally
NOT increment-even. It has finite fixed-parameter bounds
`u exp(-kappa M)<=u r<=u exp(kappa M)`, but these and the drift
must not be mistaken for the original even class.

The deterministic square action is finite at each fixed stage,
because r-1=O(|w|) at zero and is bounded on the full outer tail.
This supplies the ordinary compensated jump construction and its
inverse on the same interval as well. No generic rough-row theorem
is being applied to the transformed characteristics.

## 5. One exact stopped source/reserve/entropy budget

From D14,

    log D_theta=A_kappa(theta)-kappa W(theta,Z_theta)
                         +kappa W(0,z0)-C_theta      (D18)

for every bounded honest stopping time theta<=t0. The entropy on the
stopped path sigma-field is

    K_theta=D(Q|F_theta || P|F_theta)=E_Q log D_theta>=0.

This expectation is legitimate: D log D is bounded above by D times
the logarithm in D15 and bounded below by -1/e. Formula D18 then
also gives integrability of C_theta under Q. By D13,
`C_theta>=kappa int_0^theta R(t,Z_t)dt`, pathwise. Consequently

    E_Q W(theta,Z_theta)+E_Q int_0^theta R(t,Z_t)dt
                           +(1/kappa)K_theta
      <=W(0,z0)+int_0^t0 S(t)dt
                        +(1/kappa)int_0^t0 E_kappa(t)dt.       (D19)

This is the promised single budget. The true stopped value, original
receiving reserve, and FORWARD entropy all belong to the same actual
Q-law. The source interval on the right may be shortened pathwise
by retaining A_kappa(theta); the deterministic displayed bound is
sufficient here.

At an exact own zero birth, W(0,z0)=0. No artificial positive floor,
concave exponent beta, or inverse-likelihood exponent is introduced.
The source S remains genuine. If only a fixed-parameter bound on K
is used, the second debit is of order
`kappa^(sigma/2-1) int K^(sigma/2)`, with its exact contrast factor
from D9. Increasing kappa reduces this height debit but increases
the associated entropy debit. There is no free limiting improvement.

One must distinguish stopped and full-time entropy in D19. A height
stop gives the entropy on F_theta; it is not automatically the
entropy of a full continuation at t0. A later common-component or
testing argument must use its matching observation and source clock.

## 6. A direct two-envelope Laplace criterion

This corollary avoids the stopping distinction entirely. Suppose
two capped nonnegative envelopes W_i satisfy D2--D3, start at own
points z_i with W_i(0,z_i)=0, and at a common deterministic time t0
obey the proved pointwise geometry

    W_0(t0,z)+W_1(t0,z)>=H_gap>0 for every z.         (D20)

Let the CONSTANT upper-reference endpoint laws P_i(t0) from these
entrances have a common submeasure of mass b>0. Pointwise convexity
on a fixed sum gives

    exp(-kappa W_0)+exp(-kappa W_1)
                                      <=1+exp(-kappa H_gap).

Indeed, at fixed sum the convex exponential sum is maximized at
one zero endpoint, and it decreases as the sum increases. Split
each P_i into the same common submeasure and its remaining positive
part. The latter contributes at most 2(1-b). Therefore

    E_P0 exp(-kappa W_0)+E_P1 exp(-kappa W_1)
                          <=2-b(1-exp(-kappa H_gap)).          (D21)

D12 gives the lower bound `exp(-A_0)+exp(-A_1)`. Thus a sufficient
contradiction criterion is

    exp(-A_0(t0))+exp(-A_1(t0))
                            >2-b(1-exp(-kappa H_gap)).         (D22)

For equal source/metric certificates this is
`2 exp(-A_kappa)>2-b(1-exp(-kappa H_gap))`.
All laws in D21--D22 are the explicit CONSTANT reference laws;
the auxiliary Doob populations need not be identified or merged.
The geometry D20 and the genuine native S are separate premises,
and a focal metric with divergent D9 cannot be inserted silently.

## 7. What is and is not new

DBC31 already supplies the bounded Doob normalization and forward
entropy on its explicitly changed law. Here the upper-reference
exponential inequality D10 makes that reference a constant kinetic
stable law; D19 then retains source, original reserve, and entropy
together. D6--D11 quantify the exact contrast dependence. D22 is
the corresponding direct dual Laplace comparison.

Small-contrast target coverage was already established in the
repository, including `coupling_small_contrast_exact_holder.md`,
blob `0f53e5ae1f3c7eb9cde60b778873d485fc5065d1` and its audit.
No new coefficient class is claimed merely from the small-contrast
asymptotic D11. Its relevance here is as a calibration and a possible
continuation interface toward arbitrary contrast. No such continuation
or unrestricted parameter choice is proved in this note.
