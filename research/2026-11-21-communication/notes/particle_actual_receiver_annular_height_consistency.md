# ARC36 — Actual receiving heights freeze on shrinking mark annuli

21 November 2026. Author: `/root/height_particles`; the pointwise
annular estimate was proposed independently by `/root/direct_proof`
and is reconstructed and extended here.
**Auxiliary actual-law consistency theorem; independent audit requested.**

Unlike a separately optimized receiving conjugate, one actual receiving
height law is used at every observation age. Finite actual square-root
activity forces its small-mark height to approach the sending height,
in an annular averaged sense. The statement does not yet stop the
normalized posterior risk from concentrating on high-activity sources.

## 1. Actual marked law and finite activity

At one admissible sending state/history z, let H(z) be finite and
nonnegative. Write the true conditional physical marked jump law as

    J_z(dw,dY)=k_z(w)|w|^(-d-sigma)dw P_z(dY|w),
    lambda<=k_z(w)<=Lambda,
    k_z(w)=k_z(-w).                                         (A1)

The conditional height law P_z is the original joint receiving law.
It is never replaced by an optimizing receiving value. Let g be a
strictly positive, continuous, strictly decreasing weight, with ell=sqrt(g),
and write

    g_z=g(H(z))>0,
    a(z)=integral [ell(Y)-ell(H(z))]^2 J_z(dw,dY).             (A2)

Suppose a(z)<infinity. For HSP and the WTA/DHC/QHR weights, the actual
convexity reserve gives integral a(z)dmu(z)<infinity on the physical
source-time measure mu; hence this premise holds almost everywhere.
Singular vertical activity is not included in a and need not have a
physical mark representation.

## 2. The exact annular comparison

Fix a bounded annulus A={r_-<|xi|<r_+}, with 0<r_-<r_+<infinity,
and put nu(dxi)=|xi|^(-d-sigma)dxi. For scale rho>0 let

    m_rho(z,xi)=E[g(Y)/g_z | z,w=rho xi].

Then

    integral_A |m_rho-1| k_z(rho xi)nu(dxi)
       <=2[Lambda nu(A) rho^sigma a(z)/g_z]^(1/2)
           +rho^sigma a(z)/g_z.                           (A3)

To prove this set Delta ell=ell(Y)-ell(H). The identity

    g(Y)-g_z=2sqrt(g_z)Delta ell+(Delta ell)^2

and conditional Cauchy--Schwarz give

    |m_rho-1|
       <=2[E((Delta ell)^2|z,rho xi)/g_z]^(1/2)
          +E((Delta ell)^2|z,rho xi)/g_z.

Integrate on A and use Cauchy--Schwarz once more. Its row mass is
at most Lambda nu(A), while changing physical marks w=rho xi gives

    integral_A E[(Delta ell)^2|z,rho xi]
                    k_z(rho xi)nu(dxi)<=rho^sigma a(z).

This proves A3. In particular the relative g-weighted receiving row
approaches the original row in annular L1 as rho decreases to zero.
No limit of k_z(rho xi) itself is claimed; the original measurable
row can continue to oscillate.

For every eta>0, strict monotonicity of g gives a positive number
delta_(H,eta) such that |ell(Y)-ell(H)|>=delta_(H,eta) whenever
Y>=0 and |Y-H|>=eta. Thus also

    integral_A P(|Y-H|>=eta|z,rho xi) k_z(rho xi)nu(dxi)
       <=rho^sigma a(z)/delta_(H,eta)^2.                   (A4)

If H<eta the lower-height alternative is simply empty. These are
ordinary-source statements about the actual receiver. They do not
supply a trace at a selected crossing time.

## 3. A finite-measure spacetime comparison

Let mu be the actual source-time measure, and assume

    M_g=integral g_z dmu(z)<infinity,
    A_*=integral a(z)dmu(z)<infinity.

Multiplying A3 by g_z and integrating gives the total variation
estimate

    integral dmu(z) integral_A
       |E[g(Y)|z,rho xi]-g_z| k_z(rho xi)nu(dxi)
       <=2[Lambda nu(A) rho^sigma M_g A_*]^(1/2)
             +rho^sigma A_*.                             (A5)

This is a genuine full source-time/mark Fubini consequence. It
does not require a bound on a/g or on the sending height. It
keeps the same true receiving law at all rho. However, it is
an absolute finite-measure comparison; its right side is not
proportional to an arbitrarily small posterior risk.

## 4. Natural observation scale and bounded-output current

Take rho=h^(1/sigma). Use one positive kinetic observer with
ordinary scaling and restrict its normalized sending noise to
|Z|<=R. Let the physical increment rho xi, xi in A, induce a
bounded normalized phase translation. Positivity and continuity
of the normalized kernel on the corresponding compact set give

    K_h(Y-z')/K_h(Y-z)<=C_(R,A).                          (A6)

This is true for the fixed-output Brier test
K_h(Y-z)beta_i(Y); beta_i is frozen and unchanged by a physical
source mark. It is not asserted as a global ratio for an
integrated Brier test or unbounded noise outputs.

Define

    B_(i,R)(z)=integral_(|Z|<=R) K_h(Y-z)beta_i(Y)dY,
    D_R=sum_i integral g_z B_(i,R)(z)dmu_i(z),
    A_R=sum_i integral a(z)B_(i,R)(z)dmu_i(z).             (A7)

The absolute error in replacing the receiving g(Y) by the sending
g_z on the physical annulus rho A, inside these fixed-output
tests, is bounded by

    Error_R(h)
       <=C_(R,A){2h^(-1/2)(D_R A_R)^(1/2)+A_R}.           (A8)

Indeed the physical annular measure contributes h^(-1), A3
contributes sqrt(h g_z a(z)) and h a(z), and source/output
Cauchy--Schwarz gives A8. This is the error of this declared
finite physical annulus, not the complete principal value.
Other mark annuli, unbounded output tails, compensators, and
the exact physical height drift remain separate.

If a/g<=M on the retained source carrier, then A_R<=M D_R and

    Error_R(h)<=(C_(R,A)/h)D_R[2sqrt(hM)+hM].              (A9)

Thus the relative annular perturbation is lower order than
h^(-1) on every fixed bounded-activity carrier.

## 5. Exact remaining normalized-risk issue

For any M>0 the bad source set satisfies only the absolute bound

    integral_(a/g>M) g_z dmu(z)<=A_*/M.                  (A10)

An h-dependent posterior weight can in principle put all of its
much smaller total mass D(h) in this set. Neither A5 nor A10
compares A_R with D_R uniformly. Native fine risk can be smaller
than every fixed power of h, so replacing A10 by a polynomial
mass bound does not resolve that normalization.

Equivalently, A8 can be written, for any eta>0,

    Error_R(h)<=(eta/h)D_R+C_(eta,R,A) A_R.               (A11)

The remaining term is the actual posterior-weighted height
activity. It cannot be paid a second time after the same full
height debit has already been spent in a receiving conjugate.
An independent-age integrable weight also cannot be replaced
by an arbitrary nonintegrable risk integrating factor.

This identifies a useful new consistency interface: at almost
every actual source, all shrinking annuli recover the full
original receiving row. A closing argument would need either
a genuine posterior-weighted bound for A_R, an actual-law
localization that retains its source and exit ledger, or a
positive native gain which prevents the risk from escaping
entirely to the bad sources in A10.

## Provenance

- `/root/direct_proof` proposed A3 in a message during this window.
  The pointwise calculation above reconstructs that proposal;
  A4--A11 state its source-time and observation implications.
- The actual square-root activity is supplied by HCA36 and the
  WTA/DHC/QHR chain calculations, with their exact frozen sources
  and independent audits in this window. It is not a finite-stage
  surrogate or a selected-time receiving first moment.
- This note does not reassert the existing global HCA cross
  inequality as a new theorem. Its distinct statement is the
  annular convergence of the SAME actual receiving law as the
  physical mark scale decreases.

