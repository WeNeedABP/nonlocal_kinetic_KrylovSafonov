# The fixed-test physical-variance bridge has a universal heat-resolvent kernel

Date: 20 November 2026. Author: `/root/kinetic_mollification`.
Identifier: **FPK34**.
Status: exact canonical full-row linear identity with its true entrance,
receiver and compensation. It removes a scalar transported-clock label
from this signed representation. It does not replace a moving entropy
test or identify the physical-variance mirror with an exogenous clock.

This is an independent derivation in the chart of FPC34,
`challenge_full_row_palm_heat_chart_and_profile.md`, exact blob
**d05b22bd34f2d9a132ad34081ee10e68aa004e40**. The PMG and SFC sources
are **28ecbbb53a0fecdf012b5ba90d9ef59907bf3587** and
**b622efc540fd05f7e3aac9dc29f23d4f1f0104e3**. The test below is a
physical-base dual test held fixed, as SFC's averaged tangent permits;
it is not the entropy-optimal test at the current auxiliary fraction.

## K1. One complete frozen row

Fix an even full row k(w) with 0<lambda<=k<=Lambda, and a physical
parent z. Let P_q denote convolution by the Gaussian of ACTUAL
variance qI, so partial_q P_q=(1/2)Delta P_q. Set

    h_q(xi)=P_q k(xi),
    H_(i,q)(xi)=P_q(k u_i)(xi),
    U_(i,q)=H_(i,q)/h_q,
    V_q(xi)=xi+q grad log h_q(xi),
    J_q=I+q D^2 log h_q.                            (K1)

Here u_i(w) is the true capped height at the receiver z+(0,w).
It is positive, bounded and classical at the present finite stage.
Uniform bounds on k give the global PMG diffeomorphism and the
structural positive bounds on J_q. All displayed quantities depend
only on q and xi when the full row and source parent are frozen.

Write theta=q+ell, with q>0 the physical remaining variance and
ell>0 the elapsed physical variance. The normalized Brownian-bridge
coordinate has ACTUAL density

    gamma_ell(xi) h_q(xi)/m(theta),
    m(theta)=P_theta k(0).                          (K2)

The exogenous transported Q satisfies the exact full-row change

    nu_a(dQ)=c_a m(theta)theta^(-1-a)dtheta.         (K3)

During one mark, ell=theta s and q=theta(1-s). Hence the original
Palm factor times the actual elapsed-variance element and density is

    nu_a(dQ) theta ds [gamma_ell h_q/m(theta)]
       =c_a(q+ell)^(-1-a)gamma_ell(xi)h_q(xi)
                                             dxi dell dq.     (K4)

The factor m cancels exactly. No derivative of a source-base row
and no replacement Q=theta has occurred.

## K2. Freeze the genuine physical-base test

Fix positive covariance C, a velocity embedding D and a bounded
smooth physical-base test T_i. In the application T_i is the actual
base Hellinger test, after its common finite cap or label floor.
For a fixed b>0 define

    phi_(i,q)(v)=int T_i(y)K_(C+bqDD^T)(y-z-Dv)dy,
    partial_q phi_(i,q)=b Delta_v phi_(i,q).        (K5)

This mirror is indexed by the PHYSICAL q. The test T_i and base C
are held fixed when q,ell vary. In particular no theta derivative
of T_i is silently set to zero after first choosing a moving
entropy-optimal test.

For F(u)=u^(-p), put

    c_i=F(u_i(0))phi_(i,0)(0),
    Psi_i(q,xi)=h_q(xi)
          [F(U_(i,q)(xi))phi_(i,q)(V_q(xi))-c_i].    (K6)

The subtraction is essential. The two raw all-mark endpoint integrals
without it have infinite small-mark masses. Since h_q is caloric,
subtracting c_i h_q does not change `(1/2)Delta_xi Psi-partial_q Psi`.

At fixed theta, differentiation along ell increasing and q decreasing
gives the exact linear-observable identity

    d/dell int gamma_ell(xi)Psi_i(theta-ell,xi)dxi
       =int gamma_ell[(1/2)Delta_xi-partial_q]Psi_i dxi. (K7)

For clarity its scalar generator is also explicit:

    [(1/2)Delta_xi-partial_q](h_q F(U_i)phi_(i,q)(V_q))
      =h_q{ F(U_i)[(1/2)J_q^2:D_v^2 phi_i-b Delta_v phi_i]
             +F'(U_i)(J_q grad_xi U_i).grad_v phi_i
             +(1/2)F''(U_i)|grad_xi U_i|^2 phi_i }.  (K8)

Indeed U_i and V_q are martingales for the Doob generator
`(1/2)Delta_xi+grad log h_q.grad_xi-partial_q`.
K8 keeps the exact height current, convex source and physical-q
mirror term. For a passive cohort feature, U_i is constant on this
mark and the last two terms vanish.

## K3. Universal heat-resolvent kernel and its boundary source

The ell integration in K4 defines

    R_a(q,xi)=int_0^infinity (q+ell)^(-1-a)
                                             gamma_ell(xi)dell. (K9)

It is a positive universal kernel, independent of the full row.
As a distribution in xi at each q>0,

    (partial_q+(1/2)Delta_xi)R_a(q,xi)
                                      =-q^(-1-a)delta_0(xi).  (K10)

To prove K10, use `(1/2)Delta gamma_ell=partial_ell gamma_ell`
and integrate once by parts in ell. The boundary at ell=0 is
`-q^(-1-a)delta_0`; the remaining integral is `-partial_q R_a`.
The signs agree with increasing elapsed and decreasing remaining
variance in K7.

For compact q cutoffs and admissible spatial cutoffs, integration
by parts therefore gives

    int_0^infinity int R_a
                 [(1/2)Delta_xi-partial_q]Psi_i dxi dq
       =int R_a(0,xi)Psi_i(0,xi)dxi
                           -int_0^infinity q^(-1-a)Psi_i(q,0)dq. (K11)

The formula is understood with its cutoff boundary terms until the
compensated limits below have been justified. In particular it is
not an infinity-minus-infinity identity for the unsubtracted terms.

The endpoint kernel is explicit away from zero:

    R_a(0,xi)=C_(d,a)|xi|^(-d-2a),
    C_(d,a)=2^a pi^(-d/2)Gamma(a+d/2).              (K12)

Thus the first boundary in K11 is the original stable receiving
integral with its literal k(xi), true height and base test. The second
is the true arithmetic entrance under the physical-q mirror.

## K4. Exact compensated endpoint identity

Evenness of k gives V_q(0)=0. Let

    m_i(q)=P_q(k u_i)(0)/m(q).

Using K6 at both boundaries, K11 becomes

    c_a int R_a(0,w)k(w)
          [F(u_i(w))phi_(i,0)(w)-F(u_i(0))phi_(i,0)(0)]dw
      -c_a int_0^infinity q^(-1-a)m(q)
          [F(m_i(q))phi_(i,q)(0)-F(u_i(0))phi_(i,0)(0)]dq

      =c_a int_0^infinity int R_a(q,xi)
                    [(1/2)Delta_xi-partial_q]Psi_i dxi dq.    (K13)

The first receiving integral has the original even-compensated
meaning. Its paired small-w difference is O(|w|^2) at a classical
source. Similarly m_i(q)-u_i(0)=O(q) and
phi_(i,q)(0)-phi_(i,0)(0)=O(q), so the second integrand is
O(q^(-a)) near zero. At infinity the displayed endpoint quantities
are bounded and q^(-1-a) is integrable. These facts justify their
compensated endpoint passage at the finite classical/capped stage.

The right side may first be kept as the integrated K7 identity over
finite theta bands. Any separate use of its matrix, current and source
terms must justify that term's limit; cancellation of their sum does
not prove all of their absolute integrability. The positive bq mirror
provides inverse-q smoothing of bounded dual tests, but no hidden
unweighted full-tail second moment is assumed.

K13 is also obtained directly by integrating K7 over theta with
weight c_a theta^(-1-a). The calculation using R_a identifies exactly
why the scalar theta/Q label and the ell-Gaussian score recombine:
they have become the universal distributional boundary K10.

## K5. Honest limits of this recombination

The identity is linear in the frozen physical-base tests. It neither
estimates the sign of the right side nor manufactures positive
Hellinger Fisher from tests which are not the current optimal tests.
Using current optimal tests would introduce the theta/profile
derivatives excluded in K5.

The physical entrance in K13 is weighted by the actual m(theta)
theta^(-1-a) and has covariance C+b theta DD^T. SFC's exogenous
observer deletion is instead indexed by Q. Equating them would be
wrong when theta/Q depends on the source row. The copy mismatch,
including its actual base tests and source parents, remains to be
compared or otherwise incorporated in a new rectangle.

For a canonical residual full row obtained by the ORIGINAL kernel
split `k=lambda/2+(k-lambda/2)`, K1--K13 apply directly to k-lambda/2.
For a residual obtained instead by subtracting a common Gaussian from
each normalized transported-Q row, its h has the additional theta
profile displayed in FPC. K5 then fails, and those explicit theta
derivatives must be kept. These are different exact decompositions of
the original generator; the favorable properties of one cannot be
combined silently with the other.
