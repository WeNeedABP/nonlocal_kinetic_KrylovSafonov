# An all-tail source-weighted cone comparison with its exact density debit

Date: 20 November 2026. Author: `/root/duality_alternative`.
Identifier: **ADC35**, version 1.
Status: written auxiliary proof, self-reconstructed; independent audit requested.
The unrestricted target remains open.

The earlier TSA source-weighted two-step argument stopped at a shifted prior.
UCP32 repairs that step for bounded marks under a log-semiconvex prior.
Here an elementary Hilbert-space lifting gives an alternative valid for all
marks and every integrable prior, at the price of an explicitly displayed
uncoloured square-root-density energy. This price is not asserted to be
available in the native problem. In particular this is not the omitted
coefficient-potential estimate or a generic adjoint density theorem.

## 1. Exact statement

Fix `0<sigma<2`, two distinct real slopes `s1,s2`, and `h>0`. In phase
space `z=(x,v)` define

    D_i w=(s_i h w,w), i=1,2;  D_0 w=(0,w);
    D_X w=(h w,0);             nu(dw)=|w|^(-d-sigma)dw.

For a Hilbert-space-valued function F in L2 define the possibly infinite
unweighted energy

    E_D(F)=int dz int ||F(z+Dw)-F(z)||^2 nu(dw).

For a nonnegative integrable prior P and a bounded Hilbert-space-valued
field b, define

    E_D(P;b)=int dz P(z) int ||b(z+Dw)-b(z)||^2 nu(dw).

Choose any constant c and let `M=ess sup ||b-c||<infinity`. There exists
`C=C(sigma,s1,s2)` such that

    E_0(P;b)+E_X(P;b)
      <= C sum_(i=1,2) E_Di(P;b)
           + C M^2 sum_(i=1,2) E_Di(sqrt(P)).             (ADC1)

Every integral retains the full stable mark range. There is no smoothness,
positive lower bound, upper bound, moment, or source-receiver symmetry
assumption on P. Either side may be infinite; the substantive statement is
that finite right side implies the displayed finite left side. P may vanish.
The choice of values of b on its zero set matters to both sides and is part
of the declared field, as it must be for a receiving-value estimate.

The spatial term is exactly

    E_X(P;b)=h^sigma int dz P(z)
                       int ||b(x+w,v)-b(x,v)||^2 nu(dw).   (ADC2)

Thus this is a kinetic direction comparison, not a claim of unweighted
spatial regularity of b or regularity of an unsmoothed original carrier.

## 2. Unweighted two-slope coercivity

With any unitary Fourier convention,

    E_D(F)=2 c_(d,sigma) int |D^T(xi,eta)|^sigma
                                      ||Fhat(xi,eta)||^2 dxi deta.

This identity follows by Tonelli and Plancherel, including infinite
energies. If `u=eta+s1 h xi` and `w=eta+s2 h xi`, then

    h xi=(w-u)/(s2-s1),
    eta=(s2 u-s1 w)/(s2-s1).

The elementary inequality `|a+b|^sigma<=C_sigma(|a|^sigma+|b|^sigma)`
therefore gives

    E_0(F)+E_X(F)<=C_0[E_D1(F)+E_D2(F)].             (ADC3)

This is the valid unweighted Fourier comparison already implicit in TSA.
The new point below is to retain the complete price when returning to P.

## 3. Exact product lift and proof of ADC1

Put `R=sqrt(P)` and `F=R(b-c)`. Both belong to L2. For a phase increment e,

    F(z+e)-F(z)
       = R(z)[b(z+e)-b(z)]
          +[R(z+e)-R(z)][b(z+e)-c].                (ADC4)

Consequently, in both directions,

    E_D(F)<=2 E_D(P;b)+2 M^2 E_D(R),
    E_D(P;b)<=2 E_D(F)+2 M^2 E_D(R).               (ADC5)

These are pointwise vector inequalities integrated against the SAME
original source P; no shifted carrier is substituted. Apply the second
line to D0 and DX, then ADC3 separately to F and R, and finally the first
line to D1,D2. One obtains, for example,

    E_0(P;b)+E_X(P;b)
      <=4 C_0 sum_i E_Di(P;b)
           +6 C_0 M^2 sum_i E_Di(R).              (ADC6)

This proves ADC1. When a right-hand quantity is infinite the inequality is
automatic. Otherwise every Fourier and product operation above concerns an
L2 function with finite displayed energies, so no subtraction of infinities
or regularization passage is needed. Approximation is optional, not a premise.

Subtracting c before forming F allows the debit to use half the diameter
of the range for a real bounded field. It does not allow c to depend on z;
that would introduce its own increments.

## 4. A native use-point and an unremoved cost

For the TSA auxiliary observer, an actual posterior b=Q_h/P_h of a bounded
fixed latent tag obeys its Pearson identity along D1,D2. ADC1 transfers that
posterior's two directional square energies to the physical vertical and
scaled spatial directions PROVIDED the extra square-root-prior term is paid.
This is a complete alternative to silently replacing the shifted prior in
TSA16. It does not remove the separate infinite-mark-label issue: applying
ADC1 separately to every b_w still requires a lawful integration of all
coefficient-tag potentials.

For an original solution-dependent feature this debit is not the SCT34
signed carré current. SCT regularises a different object, using the actual
feature-change energy under the original law. Nor is it a resource supplied
by GOC/UCO's full-height constraint or by phase-flatness of their costates.

For a scalar small-power density entropy, converting the new square-root
debit to its dissipation carries the real small-power coefficient. For
`gamma>1` the pointwise comparison is

    (a^(gamma-1)-b^(gamma-1))(a-b)
       >= [4(gamma-1)/gamma^2]
                         (a^(gamma/2)-b^(gamma/2))^2.       (ADC7)

Proof: write each difference as an integral on [a,b] and apply Cauchy--Schwarz
to `r^(gamma/2-1)=r^((gamma-2)/2)`. Thus control of the corresponding
power-density lift by small-power entropy costs `gamma^2/[4(gamma-1)]`.
One must retain this inverse factor when claiming absorption as gamma tends
to one. ADC1 by itself supplies no arbitrarily small coefficient in front
of the density debit.

## 5. Why an extra prior hypothesis or debit is necessary

The following elementary test rules out deleting the last term in ADC1 for
arbitrary priors and two fixed nonzero slopes. Work in d=1 and set h=1,
s1=1,s2=2. Take P smooth, nonnegative and supported in a sufficiently small
ball around the phase origin, with integral one. The two sets of all points
reachable from this support by one D1 or D2 increment are narrow infinite
strips around the lines x=v and x=2v. Choose a compact smooth b that equals
one on a small neighbourhood of the vertical segment `{(0,v):1<=v<=2}`
and whose support misses both strips and the support of P. This is possible
when the initial ball and the chosen neighbourhood are sufficiently small.

Then `E_D1(P;b)=E_D2(P;b)=0` exactly, while `E_0(P;b)>0`: from each source
in a smaller positive-P set, a positive interval of vertical marks enters
the region b=1. All relevant lower-bound marks are bounded away from zero.
The positive square-root-density term in ADC1 correctly remains. This is
an auxiliary source-weighted comparison counterexample; P is not claimed
to solve any kinetic forward equation, and b is not a target PDE example.

## 6. Exact source mapping

The following exact sources were retrieved and read at main commit
`0a04d2e31ea495a6d9a360483f42154d694d959e`:

- TSA v2: `research/2026-11-09-signed-current/notes/two_slope_stable_auxiliary_flow_and_energy_interface.md`,
  blob `8fb435cafe4fab800edaa3892540d08d269b0fa7`, especially TSA13--16.
- UCP32 v1.1: `research/2026-11-19-morning-continuation/notes/alternative_semiconvex_prior_uphill_cone_paths.md`,
  blob `84f68b5c380d4045665e93172d34e5ecc5db7077`.
- TAF32: `research/2026-11-19-morning-continuation/notes/receiving_triangular_stable_auxiliary_flow.md`,
  blob `88b7ad126f2be716c60122ff614419979e816454`, especially TAF25--27.
- SCT34 v2: `research/2026-11-20-duality-regularisation/notes/mollification_source_paid_carre_current_transfer.md`,
  blob `1d7ef4aedf913034ef121127d760a5788049864f`, especially its distinct S18.

The proof of ADC1--7 above is direct and does not rely on an unaudited
extension of any of these statements. Next action: identify an actual
source-matched density debit in a declared dual program, or prove that a
specific posterior/observer permits an improved comparison without it.
