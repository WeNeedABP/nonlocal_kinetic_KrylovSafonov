# Independent audit: spread negative type and Hilbert transport sign reversal

Date: 2026-10-25. Reviewer: `/root/phase_selection/audit_pas`.

## Identification, scope, and verdict

CANDIDATE_VERSION:

- `spread_metric_negative_type_20261025c.md` (SNT), Git blob
  `4409e3f1cbdf763e417054921e8a4d7f516580b8`, SHA-256
  `75944f731967478ae0ef7e5a1fe7a896a3175303ce91e59a212ce52a31c3cf4c`.
- `hilbert_transport_sign_reversal_20261025c.md` (HSR), Git blob
  `e5ad747e6f9b4d94465d7feba0e26931c0959633`, SHA-256
  `660cda019d307c64315e782a2f3ca080e534639225cf3d9184ae759ec6565797`.

Both complete source files were read and hashed before the review; their
hashes remained unchanged on a subsequent check. These are the exact frozen
versions reviewed, not any later amendment.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: a separate LLM worker from the source
authors, tasked by `/root` to reconstruct the results independently. This
worker had previously audited a different static-law result, but had not
participated in the SNT or HSR derivations. The request supplied the source
locators and mathematical scope, without an inherited correctness verdict.
No further agents were spawned for this review. No numerical experiment or
formal proof verification is claimed. Every load-bearing identity below was
reconstructed directly. The exact kinetic target and repository research
procedure had been read in the previous task; they are not replaced by these
auxiliary propositions.

SCOPE_CHECKED_AND_NOT_CHECKED: all mathematical claims in SNT1--SNT5 and
HSR1--HSR4, including the final scoped consequence and the mean-only repair
observation. The MHP definition and physical transport identities were read
in `mass_hilbert_spread_primitive_20261025b.md`, inspected blob
`908a4505a989ede25eff55afe1cf7c6387ecbcc5`. The related compression-cancelled
entropy note was consulted for context only. This audit does not certify
MHP's collision theorem, numerical diagnostics, later lemmas being developed
by the authors, rough-data differentiation, moving endpoints, killing, or
the target Holder estimate.

VERDICT: **NO_GAP_FOUND** in the stated smooth auxiliary scope.

ISSUES: no material mathematical issue found. The qualifications already
in the sources are necessary: SNT4 is quadratic, SNT5 retains an unsigned
nonlinear remainder, HSR is periodic and instantaneous, and HSR4 concerns
differentiable local functionals with no explicit spatial dependence and
with weights depending only on mass. Its conclusion excludes one fixed
nonzero scalar multiple of the particular two-copy primitive as a universal
instantaneous correction in that scope. It does not exclude time-integrated
cancellation, other corrections, or higher-copy arguments. The phrase
“local posterior functional” must retain this usual meaning; spatially
nonlocal or gradient-dependent functionals are not covered by the stated
local-functional proof.

## 1. Rational-kernel conditional negative definiteness

Let D=A(x^2+y^2)-2Bxy+C with A>0, 0<=B<=A, and C>0. In particular
D>=C. The algebraic identity

    (x-y)^2/D = 1/A - [2(A-B)xy+C]/(A D)

is exact. For each r>=0,

    exp(-rD)=exp(-rC) sum_(n>=0) (2rB)^n/n!
                       [x^n exp(-rA x^2)] [y^n exp(-rA y^2)]

is positive definite. All coefficients are nonnegative, and the series
converges uniformly on compact x,y sets for fixed r. Positive integration
in r shows that 1/D is positive definite. The numerator
2(A-B)xy+C is a sum of two positive rank-one kernels; multiplying its
features by the preceding ones, or applying the Schur product theorem,
shows that the quotient is positive definite. Pairing with a zero-mass
signed measure removes the constant 1/A and proves the claimed nonpositive
quadratic form at p=1. The same proof works for complex measures using
the conjugated second factor.

For 0<p<1,

    D^(-p) = [sin(pi p)/pi] integral_0^infinity
                                      r^(-p)/(D+r) dr.

This follows by r=Ds and the positive beta integral. The p=1 result with
C replaced by C+r has the required sign for every r. Compact support and
D>=C give absolute Fubini integrability after multiplication by (x-y)^2:
the positive integral equals the bounded kernel (x-y)^2D^(-p). Thus the
integrated quadratic form retains its sign. No zero-first-moment condition
is involved in this step.

For the frozen spread, translating by the mean of u_3,...,u_N gives

    R_N^2=x^2+y^2+S0-(x+y)^2/N
         =[(N-1)/N](x^2+y^2)-(2/N)xy+S0.

The stated A,B,C therefore satisfy every hypothesis. For N=2,
R_2^2=(v-w)^2/2 gives A=B=1/2. Since p=1-sigma/2 belongs to (0,1),
SNT2 follows. Positive averaging over the frozen variables preserves the
quadratic-form inequality whenever the indicated integrals exist.

## 2. Full Gaussian-feature integration and the quadratic coefficient

For real mu, direct symmetrization gives

    e q-j^2 = (1/2) integral_(v,w) (v-w)^2
              exp(-t[(v-z)^2+(w-z)^2]) dmu(v)dmu(w).

Expanding Q^(N-2) inserts N-2 independent pi variables. Completing the
Gaussian square in z gives

    integral exp(-t sum_i(V_i-z)^2) dz
        =sqrt(pi/(Nt)) exp(-t R_N^2).

The resulting scale power is precisely t^(-sigma/2). Consequently the
complete feature integral is

    (1/2)sqrt(pi/N) Gamma(1-sigma/2)
       integral_(u~pi^(N-2)) integral_(v,w)
       (v-w)^2(epsilon^2+R_N^2)^(-(1-sigma/2))
                                      dmu(v)dmu(w) dpi^(N-2)(u).

Its sign follows from SNT2. Near t=0, absolute integration is bounded by
a constant times t^(-sigma/2), integrable for sigma<2; epsilon>0 supplies
the large-t exponential cutoff. The complex version follows by replacing
the product measure with dmu(v)dconjugate(mu)(w), which yields
Re(e conjugate(q))-|j|^2. Evenness of N is used for the subsequent MHP
identification N=2k, not for the Gaussian identity itself.

Here is a direct check of the SNT4 coefficient. At one feature, let the
homogeneous values be Q0,J0,E0 and write

    Q=Q0+delta q u, J=J0+delta j u, E=E0+delta e u.

At the instant with constant m=m0 and b=0,
Q_tau=-m0 delta j u_a and J_tau=-m0 delta e u_a. In the derivative of
F=<Q^(k-1)J,H Q^k>, the quadratic contribution from its first factor is

    m0 k [(k-1)Q0^(2k-3)J0 j q+Q0^(2k-2)e q]
                                      delta^2 <u,|D_a|u>.

The contribution from its second factor is

    -m0 k [(k-1)Q0^(2k-3)J0 j q+Q0^(2k-2)j^2]
                                      delta^2 <u,|D_a|u>.

Terms whose coefficient k-1 is zero are omitted when k=1. These expressions
use <u_a,H u>=-<u,|D_a|u> and H partial_a=|D_a|. The J0 terms cancel
exactly, giving SNT4.1 with its factor m0 k. Terms paired against an
unperturbed spatial constant vanish because H annihilates constants.
The zero first moment of mu makes the mean constant at this instant;
the zero total mass preserves posterior normalization. Fourier mode
orthogonality and the complex SNT3 form give the stated finite Fourier
extension. The integrated quadratic sign is therefore correctly oriented.

## 3. Exact nonlinear feature identity

Since Q_z=2t(J-zQ), B=Q^k obeys

    B_tau=-m0 z B_a-m0 B_az/(2t)
                    +m0(k-1) B_a B_z/(2kt B).

The nonlinear coefficient follows from
B_az=k Q^(k-1)Q_az+k(k-1)Q^(k-2)Q_aQ_z. The full MHP pairing equals
(2kt)^(-1)<B_z,H B>, since the discarded term is z<B,H B>=0.
After differentiating and integrating in z, skew-adjointness gives

    derivative = -(kt)^(-1) integral_z <B_tau,H B_z>.

The two identities needed for substitution are

    integral_z <zB_a,H B_z>
                      =(1/2) integral_z <B,|D_a|B>,
    <B_az,H B_z>=-<B_z,|D_a|B_z>.

For the first, move partial_a onto H, obtaining
-integral z<B,|D_a|B_z>, then integrate the z derivative of the quadratic
energy. These identities reproduce all three coefficients and signs in
SNT5.1. Positivity of Gaussian Q prevents division by zero. Spatial and
feature cutoffs or suitable smooth decay remain necessary for the
integrations by parts, as the source explicitly states. There is no step
that gives the final nonlinear term a sign.

## 4. Physical mass coordinates and the finite-part identity

With X_a=1/m and X_tau=b, free transport yields

    pi_tau=-partial_a[m(v-b)pi],
    m_tau=-m^2 b_a,
    b_tau=-partial_a(mS).

For example, expanding the first expression gives
-m_a(v-b)pi+m b_a pi-m(v-b)pi_a, exactly the posterior material derivative
in physical coordinates. Thus HSR1.1 uses the correct mass-coordinate
transport, including mean compression.

Let F(a,c)=E h(V_a-W_c). This is antisymmetric, while K is odd. Hence
the two differentiated slots of (1/2) integral K F contribute equally.
Integrating the first slot in a and symmetrizing gives

    P_tau=(1/2) integral_(a,c) K'(a-c) D(a,c),

where D is exactly the symmetric function defined in HSR1. The periodic
distribution K' has Fourier multiplier |n|, is pointwise -W away from
the diagonal, and annihilates constants. It follows that

    P_tau=-(1/2) integral_(a,c) W(a-c)
                         [D(a,c)-(D(a,a)+D(c,c))/2].

There is no omitted delta or constant term. For a symmetric C2 function D,
differentiate D(a,c)=D(c,a) on the diagonal: the first derivative of D(a,a)
equals twice either partial derivative there. Thus the symmetric diagonal
subtraction cancels the linear term and its bracket is O(|a-c|^2).
Since W is of order |a-c|^(-2), the displayed double integral is locally
integrable for the smooth examples.

The k=1 Gaussian-center computation gives a positive multiple of

    (v-w) integral_0^infinity t^(-sigma/2)
                                  exp(-t(v-w)^2/2)dt
      = Gamma(1-sigma/2)2^(1-sigma/2) h(v-w).

The value at v=w is the continuous zero extension. This checks the
positive sign of the MHP-to-P normalization. Smooth rapid decay and the
spatial antisymmetry justify the indicated principal-value realization;
alternatively the source's direct pair definition suffices for this audit.

## 5. Both transport signs and their exact frequency growth

For constant m0,b0, the flux difference in D equals m0(V-W), so
D=m0 E|V-W|^sigma. For independent laws P,Q, the elementary cosine
representation of |z|^sigma gives

    E_PQ|V-W|^sigma-(E_PP|V-W|^sigma+E_QQ|V-W|^sigma)/2
      =(c_sigma/2) integral |P_hat-Q_hat|^2 |xi|^(-1-sigma) dxi.

One may truncate the frequency integral first and then pass to the limit
in the individual nonnegative moment representations. Finite sigma
moments suffice. The integral is strictly positive for distinct laws,
because their continuous characteristic functions differ on an open set.
The diagonal-subtracted bracket in HSR1 is therefore nonnegative, and
the physical derivative is nonpositive, with the claimed strictness.

For pi_a=pi0+delta cos(na)mu, put
J_mu=integral |v-w|^sigma dmu(v)dmu(w)<0 for nonzero zero-mass mu.
The derivative is exactly

    P_tau=(m0 delta^2/2)J_mu
                          <cos(na),|D_a|cos(na)>.

On the circle this is -c delta^2 |n| with c>0 independent of n. Even
smooth mu has zero first moment, and two centered Gaussian densities
with their dominating positive mixture realize all positivity and moment
requirements. Every fixed velocity moment remains uniformly bounded as
the spatial frequency changes.

For the translated Gaussian family, write V-W=d+Z where
d=b(a)-b(c), Z~N(0,2S). Gaussian integration by parts gives

    D=m0 E[Z h(d+Z)] = 2m0 S E h'(d+Z)=2m0 S G(d).

This integration by parts is legitimate because h is locally absolutely
continuous, h'=p|z|^(p-1) is locally integrable, and Gaussian tails control
infinity. To verify strict decrease of G, set q=1-p in (0,1) and use

    |u|^(-q)=q integral_0^infinity R^(-q-1)1_{|u|<R}dR.

For every R>0, P(|z+Z|<R) strictly decreases for z>0: its derivative is
the difference of the Gaussian densities at R+z and R-z, divided by
the standard deviation, and is negative. Positive integration proves
that G is even and strictly decreasing. Smoothness follows by moving
derivatives onto the Gaussian density. Therefore G(0)-G(d) is nonnegative,
strict when d is nonzero, and of order d^2 near zero. Substitution gives
precisely the positive derivative HSR3.1.

The frequency scaling can be checked without assuming the nonlinear
integrand is itself a quadratic Fourier energy. For integer n>=1, split
each circle variable into its n covering preimages. The identity

    sum_(j=0)^(n-1) W((r+2pi j)/n)=n^2 W(r)

follows by differentiating the elementary cotangent sum. The n^2
preimage pairs have n repetitions of each difference; their Jacobian is
n^(-2). Consequently the double integral of W(a-c)F(na,nc) is exactly
n times the double integral of W(a-c)F(a,c), for the nonnegative,
diagonal-vanishing smooth numerator here. Negative n gives |n|.
Taking F from b(a)=B cos(a) proves the claimed exact HSR3 scaling.
Its coefficient is strictly positive whenever B is nonzero. Mass,
variance, and fixed-order velocity moments are independent of frequency.

## 6. Scope of the no-single-primitive conclusion

Write a representative local functional as
`L=integral w(m(a)) Phi(pi_a) da`, with Phi invariant under velocity
reflection and translation; the same calculation applies to a jointly
local smooth function of m and pi. It has no explicit a dependence.

For the even posterior family in HSR2, pi_a and partial_a pi_a are even,
whereas pi_tau=-m0 v partial_a pi_a is odd. Reflection invariance gives
D Phi(pi_a)[pi_tau]=0. Since b=0, also m_tau=0. Thus L_tau=0 pointwise
in the label variable, under the differentiability assumptions stated.

For HSR3 the transport derivative is tangent to the Gaussian family:

    pi_tau=m0 b_a[1-(v-b)^2/S]pi,
    S_tau=-2m0 S b_a, b_tau=0, m_tau=-m0^2 b_a.

Translation invariance makes Phi(N(b,S)) a function f(S) alone. Hence

    L_tau=[-m0^2 w'(m0)f(S)-2m0 S w(m0)f'(S)]
                                                    integral b_a da=0.

This verifies the claimed local cancellation with every coefficient
explicit. A spatial physical-coordinate integral can be rewritten in
mass coordinates by including its Jacobian in w(m); it gives the same
conclusion. The pressure budget is uniformly bounded in both families
because mass is fixed and their variances are bounded uniformly in n.

Thus, for any fixed nonzero c, the derivative of L+cP equals cP_tau on
these data. If c>0, use the translated Gaussians; if c<0, use the even
shape perturbations. It is positive and grows as |n|, whereas the proposed
frequency-independent mass/pressure budgets remain bounded. This proves
the scoped failure of such a universal instantaneous upper bound.

Finally b_tau=0 everywhere in the Gaussian example, so any differentiable
functional of the instantaneous b field alone has zero derivative there;
it cannot cancel the positive production at that instant. This supports
the source's stated next-action constraint. It does not exclude coupling
to mass or shape, different nonlocal corrections, physical-time arguments,
or the other alternatives explicitly retained in HSR4.

## Source and hypothesis checks

The load-bearing tools are elementary positive-kernel feature expansions,
the positive Stieltjes identity, Gaussian completion of the square,
periodic Hilbert-transform Fourier identities, and radial/cosine integral
representations with the stated integrability. All have been reconstructed
above. No unverified external theorem application is needed. The parameter
ranges are preserved: SNT uses epsilon>0 and 0<sigma<2; the zero-regularizer
two-copy primitive and both HSR examples use 1<sigma<2. The general-k
quadratic theorem and the nonlinear k=1 theorem are not conflated. No
claim about an actual admissible jump-kernel solution or a target
counterexample follows from these periodic free-transport diagnostics.
