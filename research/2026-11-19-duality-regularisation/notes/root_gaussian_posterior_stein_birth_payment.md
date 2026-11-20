# Gaussian posterior secants pay squared-feature bridge currents in their own carrier

Date: 2026-11-19 UTC. Author: `/root`.

Version 1.1 corrects only the SDK path; the original 78c8ad5 bytes are
preserved in the versions directory.

Status: auxiliary posterior inequality and exact homogeneous two-feature
bridge ledger; independent audit requested. The across-history current
and physical rectangle remain open. The result below uses a GAUSSIAN
observer; the arbitrary-observer estimate has a separate variance cost.

Complete antecedents read: SDK,
`research/2026-10-30-second-window/clock_bounded_stein_dilation_kernel.md`, blob
`793d9e87978f113b1b146d3c265e72f5d867919b`, especially its secant
construction SDK2--8 and actual dilation identity SDK15; WIC,
`f42941a059ff41fe78c6843cff2ccc7011efd449`; and the current
`challenge_quadratic_weighted_stein_currents.md`,
`3ae3d26ac5e716c49ea0f886889981985a5e7a92` (W). The last note supplies
an arbitrary-observation bound with variance plus Dirichlet energy.
The present Gaussian posterior argument removes that variance term
and gives a pointwise payment by the squared martingale's actual birth.

## 1. A posterior Stein upper bound needs neither evenness nor centering

Let a probability density p on R^d satisfy

    a G_(m,H)<=p<=b G_(m,H),       0<a<=b<infinity,

where H is positive definite. Its own mean need not equal m. Define
the positive secant tensor

    M_p(z)=(1/2)int_0^1 int D D^T
                    p(z+(1-t)D)p(z-tD)dD dt.             (G1)

The two-independent-copies calculation gives, distributionally,

    div M_p=-(z-E_p Z)p.                                 (G2)

Indeed `Cov(Z,phi(Z))` equals one half the expected product
`(Z-Z')[phi(Z)-phi(Z')]`; integrating the derivative along the
secant gives G1. Thus centering at the comparator's mean is unnecessary.

SDK's Gaussian secant estimate and an affine change of variables give

    0<=M_(G_(m,H))<=C_d G_(m,H) H.

The Gaussian SECANT tensor is not generally equal to `G H`; the latter
is a different Gaussian Stein tensor. The upper estimate is all that
is needed. Positivity of the integrand in G1 yields

    0<=tau_p:=M_p/p<=C_d (b^2/a)H.                       (G3)

No lower ellipticity bound for tau_p is asserted or needed. For any
bounded function h in the p-weighted H1 form domain, G2 and approximation
give the vector identity

    Cov_p(Z,h^2)=2E_p[tau_p h grad h].                    (G4)

Consequently

    |Cov_p(Z,h^2)|^2/E_p h^2
          <=4E_p|tau_p grad h|^2
          <=C ||H||^2 E_p|grad h|^2.                    (G5)

The quotient is defined as zero when E h^2=0. The corresponding plain
feature bound is `|Cov_p(Z,h)|^2<=C||H||^2 E|grad h|^2`.
These are upper Stein estimates; no posterior diffusion or new
martingale law is constructed.

## 2. Apply the lemma to an actual Gaussian observation

Condition on one actual incoming history j and one original clock mark
q. At bridge fraction s in (0,1), W has density

    p_(j,s)(w)=f_j(w/sqrt(Q_j s)) G_(0,Q_j s I)(w),
    a_0<=f_j<=b_0,       c_0 q<=Q_j<=C_0 q.

Observe `O=z_j+L W+N_S`, where S is positive definite and N_S is an
independent Gaussian. Multiplying the two Gaussian factors shows that
the conditional density of W at EVERY output o is a bounded tilt of
a Gaussian of covariance

    H_(j,s,o)=[(Q_j s)^(-1)I+L^T S^(-1)L]^(-1)
                  <=Q_j s I.                           (G6)

Its mean can depend on o; the covariance in G6 does not. Normalization
keeps the posterior tilt between a_0/b_0 and b_0/a_0. Hence G5 applies
with constants independent of o, the shift z_j, the noise scale and L:

    |Cov_j(W,h^2|O=o)|^2/E_j(h^2|O=o)
                  <=C(qs)^2 E_j(|grad h|^2|O=o).        (G7)

This is stronger than the arbitrary-observer lemma exactly because a
Gaussian observation supplies the pointwise posterior Gaussian bounds.
An unrevealed Student convolution is not automatically such an observer.
Conditioning on a Student latent variance changes the history mixture
and must retain that additional history current; no such step is used
here.

## 3. Square-root terminal martingales and their positive birth

For each j and i=0,1 let h_i(s,w) be the actual bridge conditional
expectation of a bounded terminal square-root feature. It satisfies
the backward bridge equation. Let C_(j,s)(w) be the covariance per
unit bridge fraction, with

    c_1 q I<=C_(j,s)<=C_1 q I,
    div(C_(j,s)p_(j,s))=-w p_(j,s)/s.

The squared population f_i=p h_i^2 has the EXACT equation

    partial_s f_i=(1/2)div^2(C f_i)-div J_i+B_i,
    J_i=2p h_i C grad h_i,
    B_i=p |grad h_i|_C^2>=0.                           (G8)

Expanding the derivatives verifies the factor two in J_i and the
coefficient one in B_i. The Stein identity then gives

    div(C f_i)=-w f_i/s+J_i,
    partial_s f_i=-(1/(2s))div(w f_i)
                                  -(1/2)div J_i+B_i.   (G9)

In particular a squared population is NOT conservative. Its positive
mass birth is exactly the quadratic variation of its square root.

Use the same Gaussian observation for every i and j, and let

    S(s)=S_*+c_obs q(1-s) L L^T,       c_obs>0.

An arbitrary finite mixture pi(dj) of actual incoming histories is
allowed. Denote by p_j^O the unweighted observed component, and put

    n_i=int p_j^O E_j(h_i^2|O) dpi,
    D_i=int p_j^O E_j(W h_i^2|O) dpi,
    J_i^O=int (2p_j h_i C_j grad h_i)^O dpi,
    B_i^O=int (p_j |grad h_i|_(C_j)^2)^O dpi.

The same symbol J_i in the rest of the note means this observed
current. Keep the birth B_i=B_i^O as well. The exact observed equation is

    partial_s n_i=-(1/(2s))div(L D_i)
        -(1/2)div(L J_i)
        -(c_obs q/2)D^2:(L L^T n_i)+B_i.               (G10)

The covariance derivative has the ANTI-HEAT sign. No actual
coefficient or receiving population has been replaced by a new prior.

## 4. Pointwise own-carrier current payment

Separate the increment current at the component level:

    F_j(o)=E_j(W|O=o),
    R_i=int p_j^O Cov_j(W,h_i^2|O) dpi,
    D_i=int p_j^O E_j(h_i^2|O) F_j dpi+R_i.            (G11)

The quadratic perspective and G7 imply pointwise in the common output

    |R_i|^2/n_i<=C q s^2 B_i.                        (G12)

Here the lower bound C_j>=c_1 q I turns the squared gradient in G7
into the EXACT birth B_i. Similarly, conditional Cauchy-Schwarz and
C_j^2<=C_1 q C_j give

    |J_i|^2/n_i<=4 C_1 q B_i.                        (G13)

The quotients extend by zero on n_i=0. Both inequalities retain the
possibly very small actual feature carrier n_i. There is no forward
entropy of h_i^2 and no division by a rare component mass.

## 5. Exact homogeneous Brier ledger and both useful orientations

Put `N=n_0+n_1`, `u=n_1/N`, and define

    E=int n_0 n_1/N,
    F=int N |L^T grad u|^2,
    B=int [u^2 B_0+(1-u)^2 B_1].

The derivatives of the homogeneous risk with respect to n_0,n_1
are respectively u^2 and (1-u)^2. From G10, including its birth,

    E'=-(1/s)int K_D.L^T grad u
                  -int K_J.L^T grad u-c_obs q F+B,
    K_D=(1-u)D_1-u D_0,
    K_J=(1-u)J_1-u J_0.                             (G14)

Thus the birth is favourable in a LOWER risk/source inequality;
the anti-heat term is negative. These signs must not be interchanged
when deriving an upper Fisher bound.

Write

    K_D=K_history+K_within,
    K_within=(1-u)R_1-u R_0,
    K_history=int p_j^O[(1-u)E_j h_1^2-u E_j h_0^2]F_j dpi.

A second quadratic perspective gives

    |K_within|^2/N<=u^2 |R_0|^2/n_0
                         +(1-u)^2 |R_1|^2/n_1,

and the same inequality for K_J. Consequently G12--13 yield

    int |K_within/s+K_J|^2/N<=C_* q B.              (G15)

For every eta>0, Cauchy-Schwarz followed by Young gives

    |int (K_within/s+K_J).L^T grad u|
                         <=eta B+C_*/(4eta) q F.    (G16)

Taking 0<eta<1 in the LOWER orientation of G14 proves

    E'+[c_obs+C_*/(4eta)]q F
              +(1/s)int K_history.L^T grad u
                                      >=(1-eta)B.  (G17)

This pays the within-component terminal-weight corrections locally
by their positive birth, at the price of a fixed addition to the
anti-heat Fisher coefficient. In particular no separate per-lag
terminal-capacity debit is required for G17.

For completeness, the UPPER Fisher orientation instead gives, for
each 0<epsilon<1,

    (1-epsilon)c_obs q F
       <=-E'-(1/s)int K_history.L^T grad u
                      +[1+C_*/(4epsilon c_obs)]B.   (G18)

Here B remains a genuine positive cost. It may be paid by the actual
terminal-martingale bracket if the coherent chronology has been
proved. It is not cancelled by calling it favourable in the other
orientation. Equations G17 and G18 are different uses of the same
exact identity, not two estimates to add together.

All displayed differential identities first hold with positive
Gaussian covariance, smooth bridge approximations and positive
denominator regularizations on compact fraction intervals. G12--16
provide the uniform nonnegative current/energy bounds for the stated
form-domain and mixture passages. Endpoint or full physical-clock
limits require their separately established chronology and traces.

## 6. What this resolves and the remaining obligation

The actual conditional square-root current and the within-component
increment current now have a pointwise payment by the SAME birth,
in the SAME small two-feature carrier. This improves the earlier
arbitrary-observer estimate precisely in the Gaussian case. It does
not control K_history, which contains differences between incoming
histories, nor the covariance-frame derivative when an additional
observer parameter changes. A Gaussian amplitude comparison or a
paid spatial frame would still have to handle that history current
and both physical entropy faces. No spatial minorization or complete
Holder estimate is claimed.
