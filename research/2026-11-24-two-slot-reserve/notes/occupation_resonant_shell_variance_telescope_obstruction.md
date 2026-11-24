# A genuine Gaussian coefficient variance defeats the normalized radial telescope

Date: 24 November 2026 UTC. Author: `/root/repository_state`.
Identifier: **RSV38**, version 1.
Status: written exact auxiliary counterexample. It refutes the bounded
coefficient-only amplitude/age telescope formulated below, including a natural
shell-centered version. It is **not** a counterexample to the target Hölder
estimate or to an occupation estimate exploiting the actual evolving law.
Independent audit requested.

## 1. Sources, new question, and what is already known

The exact target is the marked block in `launch_message.txt`, blob
`524f80602f92cc3a7529e4dff5a6d3a849de0c50`. It permits arbitrary measurable
increment-even rows between fixed positive ellipticity constants.

The source PKR37,
`../../2026-11-23-selected-repair/notes/challenge_progressive_kinetic_occupation_recovery.md`,
records the progressive Brownian occupation mechanism and the unproved jump
transfer. The more precise RWT37,
`../../2026-11-23-selected-repair/notes/challenge_radial_age_weight_telescope_and_native_projection_gate.md`,
blob `f65c238529eac0e12565286fa2a857c7060e03e5`, already proves that the proposed
finite radial weight has age-independent mass, its exact dilation distance,
and both signed telescope identities. Its matching root audit is
`ef8968d8f0d2c268c16ada7152bc6065d0c2a713`. Constant normalization is therefore
an inherited identity, not a new result here.

The local Brownian calculation is available in HPR,
`../../2026-10-30-second-window/age_hao_zhang_primary_rectangle_reconstruction.md`,
blob `21d444640e21f14562faea66169944a3793e6160`, a saved reconstruction of
Hao--Zhang, arXiv:2609.15534v1, Section 2. Direct attempts in this run to open
both the official PDF and HTML returned `DisabledError`. No new inspection of
the original article is claimed. All equations proved below are independent
Gaussian and radial calculations; they require no external theorem from it.

The new question is whether the remaining radial mismatch in RWT can be
eliminated because the coefficient potential is a *genuine conditional
variance*, or by subtracting its mean across the normalized mark shells.
RWT's generic bounded-potential estimate alone did not answer that question.
This note constructs an actual Gaussian coefficient potential for which each
small age has a strictly positive amplitude drop. Natural shell centering
does not remove it.

## 2. Exact radial normalization and a genuine kinetic covariance

Fix any d>=1, 0<sigma<2, and 0<lambda<Lambda. Write

    nu_sigma(dw)=c_nu |w|^(-d-sigma)dw,
    eta_tau(w)=tau min(|w|^2 tau^(-2/sigma),1),
    Z_sigma=c_nu |S^(d-1)|[1/(2-sigma)+1/sigma],
    pi_tau(dw)=eta_tau(w)nu_sigma(dw)/Z_sigma.          (R1)

RWT proves that pi_tau is a probability and is the dilation of pi_1 by
a=tau^(1/sigma). Under the radial change |w|=a u, its probability density is

    rho_sigma(u)=c_sigma u^(1-sigma),   0<u<1,
                =c_sigma u^(-1-sigma), u>1,
    c_sigma=sigma(2-sigma)/2.                         (R2)

In particular int rho_sigma=1. Neither the dimension nor c_nu occurs in
this normalized radial density.

Take phase z=(x,v) in R^(2d), and let mu be the standard Gaussian probability
on that space. All Gaussian kernels in this note use their *actual covariance*.
Set n=2d and

    Gamma_tau=tau^(2/sigma)
       [[tau^2 I/3, -tau I/2],[-tau I/2,I]].           (R3)

This is a positive kinetic covariance with the correct spatial and velocity
scales. It tends to zero in operator norm, and its v_1 variance is exactly
tau^(2/sigma)=a^2. It is increasing in Loewner order. Indeed, with h=2/sigma>1,
the derivative is tau^(h-1) times the block matrix with scalar entries
(h+2)tau^2/3, -(h+1)tau/2, h. Its determinant is
tau^2(h-1)(h+3)/12>0 and its diagonal entries are positive.

Fix amplitudes 0<theta_0<theta_1 and density power 1<=gamma<2. The argument
also works at gamma=2, but the displayed range matches the intended method.
For any positive covariance C let K_C be its normalized Gaussian density,

    P_C=K_C*mu,
    B_(C,w)=K_C*(q_w mu)/P_C,
    V_w(C)=int P_C^gamma B_(C,w)^2 dy.                (R4)

This is the actual density-power coefficient potential, using the original
prior as its conditioning measure. It is not an arbitrarily prescribed
bounded function of age and mark.

## 3. One fixed admissible coefficient row and its exact potential

Put m=(lambda+Lambda)/2 and e=(Lambda-lambda)/2>0, and define

    q(z,w)=m+e sin(v_1/|w|),    w!=0.                 (R5)

The row is measurable, independent of t and x, even under w->-w, and belongs
to [lambda,Lambda] at every source and every nonzero mark. Therefore
q(t,x,v,w)|w|^(-d-sigma) satisfies the target's kernel assumptions. It is
smooth in v for every fixed nonzero w. No derivative in w will be used.
No solution of the target equation or stationary law is asserted here.

Let ell be the unit vector selecting v_1, and write

    S_C=C(I+C)^(-1),       T_C=(I+C)^(-1),
    H_gamma(C)=int P_C^gamma
       =(2pi)^(n(1-gamma)/2) gamma^(-n/2)
                                  det(I+C)^((1-gamma)/2). (R6)

Completing the square in the joint density of Z and Y=Z+N_C gives
Z conditional on Y=y as Gaussian with mean T_C y and covariance S_C.
Consequently, for r=|w|,

    B_(C,w)(y)=m+e exp[-ell^T S_C ell/(2r^2)]
                                  sin(ell^T T_C y/r).    (R7)

The normalized density P_C^gamma/H_gamma(C) is Gaussian with covariance
(I+C)/gamma. Its odd sine integral vanishes, and the characteristic function
of that Gaussian evaluates its sine square. This gives the exact formula

    V_w(C)=H_gamma(C) {
       m^2+(e^2/2) exp[-ell^T S_C ell/r^2]
               [1-exp(-2 ell^T T_C ell/(gamma r^2))]}.    (R8)

Thus the potential is uniformly bounded by
(m^2+e^2/2) H_gamma(0) for all positive covariances. Its matching density-power
edge H_gamma(C) is also bounded by H_gamma(0), including as C tends to zero.

## 4. A positive amount of amplitude dissipation at every small mark scale

Define the exact normalized amplitude drop

    D_tau=int [V_w(theta_0 Gamma_tau)
                   -V_w(theta_1 Gamma_tau)]pi_tau(dw).  (R9)

It is nonnegative: for each fixed label, the perspective (P,Q)->Q^2/P^(2-gamma)
is convex for 1<=gamma<=2, so Gaussian garbling decreases its integral. The
same sign also follows from the explicit formula along scalar amplitudes.

At r=a u, with fixed u>0, one has

    ell^T S_(theta Gamma_tau) ell/(a^2 u^2) -> theta/u^2,
    ell^T T_(theta Gamma_tau) ell -> 1,
    H_gamma(theta Gamma_tau) -> H_gamma(0).           (R10)

For the first limit, S_C=C-C^2(I+C)^(-1) and ||C||=O(a^2) at small tau;
the error divided by a^2 is O(a^2). The second exponential in the bracket
in (R8) therefore tends to zero. Substitution into (R8), followed by dominated
convergence against the fixed probability rho_sigma(u)du, proves

    D_tau -> L_(sigma,gamma,theta_0,theta_1)
       :=(e^2/2) H_gamma(0)
          int_0^infinity rho_sigma(u)
                  [exp(-theta_0/u^2)-exp(-theta_1/u^2)]du
       >0.                                           (R11)

The strict sign holds because the integrand is positive for every u>0.
In particular there is tau_0>0 such that D_tau>=L/2 for 0<tau<=tau_0.
For any 0<R<=tau_0,

    int_epsilon^R D_tau d tau/tau
                         >=(L/2) log(R/epsilon).     (R12)

This is a logarithmic divergence for one fixed ellipticity tuple and one
fixed coefficient row. The fine density-power edge remains bounded:

    sup_(epsilon>0) H_gamma(theta Gamma_epsilon)
                                      <=H_gamma(0).  (R13)

It follows that no constant independent of epsilon can bound (R12) solely
by that edge, or by a fixed finite logarithmic band of such edges. A fixed
positive multiplier gamma-1 does not remove this divergence when gamma>1.

The corresponding age-dilation expression also has a positive limit. For
b>1, replace theta_0 Gamma_tau and theta_1 Gamma_tau by Gamma_tau and
Gamma_(b tau). In (R11) the exponents become 1 and b^(2/sigma). The differing
kinetic shape at age b tau does not alter the limit, because only its leading
velocity variance enters (R10).

## 5. Exact shell centering does not repair the bound

Center the *coefficient itself* at each age, on its original source:

    qbar_tau(z)=int q(z,w)pi_tau(dw),
    qtilde_(tau,w)(z)=q(z,w)-qbar_tau(z).             (R14)

For this fixed tau, keep the same centered labels when comparing the two
Gaussian amplitudes. Their genuine variance potential is

    Vc_tau(C)=int pi_tau(dw)
       int P_C^gamma |E[qtilde_(tau,w)(Z)|Y_C=y]|^2dy
       =int V_w(C)pi_tau(dw)-V_(qbar_tau)(C).         (R15)

The identity follows by expanding the square and using the same conditional
law for every mark. Thus it is genuine shell centering, not merely a scalar
subtraction from a formal telescope. It still decreases under Gaussian
garbling for fixed tau.

Write qbar_tau=m+e_tau. With a=tau^(1/sigma),

    e_tau(z)=e int_0^infinity rho_sigma(u)
                                      sin(v_1/(a u))du. (R16)

Changing t=1/u writes this as the sine transform at frequency v_1/a of the
integrable density

    g_sigma(t)=c_sigma t^(sigma-1), 0<t<1,
              =c_sigma t^(sigma-3), t>1.             (R17)

To see its transform tends to zero without any coefficient regularity
premise, truncate t to [delta,R], approximate its integrable density there
in L1 by step functions, and integrate each step's sine explicitly. The
discarded tails and approximation error are uniformly bounded by their
L1 masses; then take the frequency to infinity. This proves e_tau(z)->0
for v_1!=0; for v_1=0 it is already zero. Since |e_tau|<=e, dominated
convergence gives

    ||e_tau||_(L2(mu)) ->0.                           (R18)

For every covariance C, conditional Cauchy--Schwarz gives

    int P_C^gamma |E[e_tau(Z)|Y_C]|^2
       <=||P_C||_infinity^(gamma-1) int e_tau^2 dmu
       <=(2pi)^(-n(gamma-1)/2)||e_tau||_(L2(mu))^2.    (R19)

The conditional mean of e_tau is odd, while P_C is even, so the cross term
with m vanishes exactly. Hence

    V_(qbar_tau)(C)=m^2 H_gamma(C)+o(1),              (R20)

uniformly over C, with the o(1) in the nonconstant term controlled by (R19).
In particular the difference between its values at theta_0 Gamma_tau and
theta_1 Gamma_tau tends to zero. Equations (R11) and (R15) therefore prove

    Vc_tau(theta_0 Gamma_tau)-Vc_tau(theta_1 Gamma_tau)
                       ->L_(sigma,gamma,theta_0,theta_1)>0. (R21)

The centered amplitude-drop age integral has the same logarithmic divergence.
Subtracting only the scalar radial mean of V cannot do better: the signed
weight difference already has total mass zero, so that scalar subtraction
does not change its integral at all.

## 6. Dyadic consequence and exact relation to the earlier radial debt

Let tau_j=R b^(-j), b>1. Either amplitude drop in (R11) or (R21) is at
least L/2 for all sufficiently large j. Thus the sum of the first N such
small-scale drops grows at least linearly in N. It cannot be bounded by
a telescoping difference of uniformly bounded nonnegative control values,
nor by a fixed finite collection of such boundary differences with uniformly
summable coefficients. A compensating budget must itself count new scales,
use additional structure of the row/prior/history, or change the actual
quantity being controlled.

RWT's cancellation for a mark-independent coefficient is still exact. For
the row (R5), the mark r carries source frequency 1/r. The Gaussian at age
tau loses a definite amount of that coefficient's information when r is
comparable to tau^(1/sigma). The normalized mark measure always allocates
positive mass to exactly those marks. Although its *total mass* is fixed,
it continually encounters a new coefficient frequency. Equations (R8)--(R21)
make this mechanism an exact potential calculation, rather than a generic
bounded-label or Hilbert-factorization warning.

## 7. Surviving research directions and non-conclusions

This refutes a direct coefficient-only jump analogue of the HPR amplitude
telescope in which the normalized radial Gaussian coefficient potential is
paid solely by a bounded fine density-power edge. It also refutes its natural
sourcewise shell-centered version. All labels remain bounded, increment-even,
and within one fixed ellipticity tuple; no derivative of a measurable mark
coefficient was used.

The prior here is an admissible smooth probability at one frozen physical
time. It is not proved to be the positive-time marginal of the state-dependent
jump process generated by (R5), nor a native sharp-family history. Therefore
this is not a counterexample to a history-dependent occupation estimate or to
the target Hölder statement. A successful progressive argument would have to
use its actual forward equation to pay this scale-replenishment term, or
introduce a different physical projection whose budget is genuinely paid.
RWT's curvature-weighted potential and SCG's selected signed covariance remain
possible resources only with their explicitly missing current representations.

Next executable action: derive the smoothed *physical* density-power identity
for the jump adjoint equation and test whether its signed receiving term
cancels the replenishment exhibited by (R11). A new estimate must retain the
actual source-dependent q and may not replace it by a frozen shell mean or
infer a bound from normalization alone.

