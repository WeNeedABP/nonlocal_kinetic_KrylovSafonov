# A revealed future stable covariance cancels the passive constant floor

Date: 22 November 2026. Author: `/root/proof_challenge`.
Identifier: **RFC35**.
Status: proposed complete passive-law theorem; independent audit requested.
The actual field-color completion and unbounded Euler cost of true killing
are expressly not covered by the cancellation below.

## 1. Exact inputs, actual priors, and scope

The complete GFC28 source and its audit were reread:

* `../../2026-11-17-evening-continuation/notes/product_gaussian_finite_mark_binary_power_current.md`,
  **2e8c26a824096a5be95171fd9fd5ecef1d4dd8dd**;
* `../../2026-11-17-evening-continuation/audits/receiving_audit_gaussian_finite_mark_power_current.md`,
  **144bbd75bcbd0bdc388fdfd593f704d264a906b4**.

They prove the full even-row Gaussian power-current lower bound
`J_q>=-p C ||Gamma^(-1/2)L||^sigma E_Gamma`, for actual passive
colored priors and an allowed row, with a fixed positive regularization
that has bounded first variations. Their Gaussian covariance-copy
Fisher comparison is not assumed here.

Let mu_0(t),mu_1(t) be two finite positive passive colored phase laws,
with conserved masses and source-even velocity rows in [a,b], a>0.
The rows may retain a latent index or differ between the colors;
the starred source array is always their actual sum. There are NO
unrecorded births, kills, or field-color reactions in the theorem.
Write free coordinates y=(x-tv,v), so a physical velocity jump w
has displacement

                             L_t w=(-tw,w).                     (R1)

All observations are applied to these same actual free-coordinate
priors. Fix 0<p<=1/2 and, for a positive covariance Gamma, put

    P_i=g_Gamma*mu_i(t),       P=P_0+P_1,
    F_p(Gamma;mu(t))=int P^(1-2p)P_0^p P_1^p.                  (R2)

The total mass is M, so 0<=F_p<=M. The theorem also holds first for
the GFC fixed regularization `P[u(1-u)+epsilon]^p`; the limit
epsilon down to zero is taken on each closed terminal-time band.

An earlier revealed-bin birth calculation is GSB, audited at
**94cbc229544b497e7a1d84bbf4744cacc75aa56b**. Its revealed object
is a velocity birth scale and it does not give the future-copy
cancellation here. The old standard-copy identity, exact
**e408d5a447d86aa2e26fb8b807dcd2c12fbe1967**, uses an UNREVEALED
stable kernel and retains its live-field cross terms. Neither is
silently replaced by the present passive observer.

## 2. Independent future covariance and its exact removal derivative

Choose a strict constant stable floor c=a/2. A positive measure
`m_c(ds)=C_(d,sigma)c s^(-1-sigma/2)ds` can be normalized so that

    L_c f(v)=int_0^infinity [g_s*f(v)-f(v)]m_c(ds).              (R3)

Indeed integrating `g_s(w)s^(-1-sigma/2)` in s gives a positive
constant times |w|^(-d-sigma). The symmetric Gaussian formula
includes the usual paired interpretation of small velocity marks.

Let S be the positive subordinator with this Levy measure, independent
of the ENTIRE actual physical history, its rows, and its entrance bit.
For a terminal parameter T define

                     Gamma_t^T=int_t^T L_u L_u^T dS_u,
                     0<=t<T.                                  (R4)

The integral is finite and strictly positive definite almost surely:
the subordinator has finite variation on finite intervals and positive
increments on two separated time intervals, whose L_u directions span
the phase space. The observation reveals Gamma_t^T to its observer.
The entropy under study is therefore

                mathcal E_T(t)=E_S F_p(Gamma_t^T;mu(t)),        (R5)

with the entropy evaluated BEFORE averaging over S. This is not the
entropy of the unrevealed stable mixture density.

For a fixed source prior define the covariance-addition generator

    B_t F(Gamma)=int_0^infinity
              [F(Gamma+sL_tL_t^T)-F(Gamma)]m_c(ds).             (R6)

Independent increments give the exact future-removal identity

    partial_t E_S F(Gamma_t^T)=-E_S B_t F(Gamma_t^T).            (R7)

One can prove it first for finite mark truncations, then pass by
monotone covariance approximation and the derivative bounds on
positive time bands. Equivalently, split off the small independent
interval [t,t+dt]; its covariance is added to the remaining future
covariance and produces the positive generator B_t in the reverse
comparison. No physical coefficient is evaluated at a future state,
and no source row is changed after seeing S.

## 3. Concavity pays the exact copy, without local Fisher identification

For fixed Gamma, the functional F_p is concave in the two positive
source measures and is homogeneous of degree one. If Q_s^t denotes
simultaneous convolution of both priors by the Gaussian displacement
L_t sqrt(s)Z, concavity gives

    D_mu F_p(Gamma;mu)[Q_s^t mu-mu]
       >=F_p(Gamma;Q_s^t mu)-F_p(Gamma;mu)
       =F_p(Gamma+sL_tL_t^T;mu)-F_p(Gamma;mu).                  (R8)

Integrating R8 with the EXACT measure m_c in R3 proves that the
physical passive constant-floor entropy current satisfies

                            J_c(Gamma)>=B_t F_p(Gamma).        (R9)

This is a finite Gaussian-convolution comparison, not an assertion
that a stable dissipation dominates a local heat Fisher term.

Split each actual row as q_i=c+(q_i-c). The remaining rows lie in
[a/2,b-a/2]. GFC28 applies to those same remaining passive currents,
with their actual source labels, and gives

    J_q(Gamma)>=B_t F_p(Gamma)
                  -p C_(d,sigma,a,b) kappa_t(Gamma)^sigma
                                             F_p(Gamma),
    kappa_t(Gamma)^2=||L_t^T Gamma^(-1)L_t||.                   (R10)

Thus the positive term in R10 cancels R7 exactly after averaging over
the independent future covariance. The only adverse term is its
weighted inverse-covariance clock.

## 4. The weighted clock has the correct sign of correlation

The functional F_p is nondecreasing under addition of a positive
semidefinite covariance. This is the ordinary data-processing/Jensen
inequality for the concave degree-one density functional: adding
independent Gaussian noise cannot decrease its integral.
In contrast, kappa_t(Gamma)^sigma is nonincreasing in Gamma in the
positive semidefinite order.

The future covariance is a sum of independent positive semidefinite
Poisson contributions. The elementary product-measure association
inequality therefore gives

    E_S[kappa_t(Gamma_t^T)^sigma F_p(Gamma_t^T)]
       <=E_S[kappa_t(Gamma_t^T)^sigma]
                                      E_S[F_p(Gamma_t^T)].     (R11)

For clarity, partition a finite truncated time/variance mark space
into cells and hold each cell's positive matrix fixed. Its independent
Poisson counts are scalar variables. Increasing functions of independent
variables have nonnegative covariance, by the two-copy one-variable
identity followed by induction; apply this to F_p and minus a bounded
truncation of kappa^sigma. Refine the cells, then remove the mark
cutoffs and a temporary positive covariance floor. Boundedness of F_p
and the inverse moment below justify the limits. This proof is valid
because the future clock is independent of the actual prior; conditioning
the prior on that clock would invalidate this step.

Put tau=T-t. Choose two short separated subintervals of [t,T], each
of length comparable to tau, and denote their subordinator masses by
S_1,S_2. For every (xi,eta), the two separated families of vectors
(-u xi+eta) give

    int_t^T |eta-u xi|^2 dS_u
       >=c_1 min(S_1,S_2)
                    [tau^2|xi|^2+|eta-t xi|^2].                (R12)

To verify this, minimize the linear expression separately over the two
closed intervals; their fixed relative separation bounds the sum of
the two squared minima below by the displayed quadratic form. Apply
the scalar argument componentwise. Consequently

                    kappa_t(Gamma_t^T)^sigma
                            <=C min(S_1,S_2)^(-sigma/2).

For beta=sigma/2, a subordinator increment over length ell has Laplace
transform exp(-C c ell z^beta). The identity
`x^(-beta)=Gamma(beta)^(-1) int_0^infinity z^(beta-1)e^(-zx)dz`
then gives its negative beta moment C/(c ell). Hence

                  E_S kappa_t(Gamma_t^T)^sigma<=C/(c tau).     (R13)

R11--13 and R7--10 prove the passive clock inequality

                     d mathcal E_T/dt
                        >=-p gamma mathcal E_T/(T-t),          (R14)

with gamma depending only on d,sigma,a,b. It is independent of p,
the source prior, and any modulus of the source rows.

## 5. Full-tail and weak-law justification

On a closed band t<=T-epsilon, first use GFC's positive regularization.
Its first variations are bounded and its Gaussian backprojections have
bounded derivatives at a fixed positive covariance. The full even-row
current is then an ordinary absolutely convergent pairing. The constant
floor comparison R8 also has ordinary meaning; its large-variance
integrand is bounded, and its small-variance increment is controlled by
the Gaussian derivative. The necessary inverse covariance moments of
every fixed order follow from the same Laplace calculation as R13.

Finite symmetric physical annuli, finite subordinator variance cutoffs,
and time smoothing justify the chain rule first. The bounds in GFC and
R11--13 pass to the full marks, while all nonnegative concavity reserves
can be retained or passed by Fatou. Remove the entropy regularization
on the fixed terminal band before considering a fine face. This order
does not claim an unregularized decomposition into separately finite
stable gains and losses. It retains every actual physical receiver.

These steps apply to the usual finite-measure weak forward equations
with the stated conservative passive rows. Alternatively R14 may be
read first for any classical finite-annular realization with the full
constant background; the same constants and the weak limiting passage
above are unchanged.

## 6. Revealed fine face and its exact limitation

Suppose, additionally, that at almost every calendar time the two passive
source supports have Euclidean phase distance at least delta>0. The
free coordinate map and its inverse have bounded norms for T in a fixed
compact interval. Gaussian nearest-support decoding and Holder give

    F_p(Gamma;mu(t))<=C_d^p M
                           exp[-c p delta^2/||Gamma||].         (R15)

Also `||Gamma_t^T||<=C_T(S_T-S_t)`. The elementary stable-subordinator
tail bound `P(S_T-S_t>s)<=C c tau s^(-beta)` follows by splitting its
large jumps and applying Markov to the truncated smaller ones. For
A>0, integration of `d(exp(-A/s))` against this tail yields

    E exp[-A/(S_T-S_t)]<=C c tau A^(-beta).                     (R16)

Therefore, at each fixed positive separation and fixed p,

                         mathcal E_T(t)<=C_(p,delta) M(T-t).    (R17)

The fine-face exponent is ONE. Averaging the Gaussian conditional
entropy after revealing the covariance is essential: this is not the
power-p tail exponent of the entropy of an unrevealed stable mixture.
For p gamma<1, R14 and a nonzero coarse value contradict R17 in a
conservative separated-support population. This is a valid passive-law
consequence, not yet the native regularity theorem.

If a true killing measure is present, its term is the ACTUAL Gaussian
backprojected first variation integrated at the true killing receiver,
and then averaged over S. Those derivatives are unbounded for small p.
This note does not bound that term by the killing mass, or replace it
by p times that mass. The bounded-gradient Brier alternative has no
tunable small p and therefore keeps its usual contrast-dependent clock.

Likewise, for the actual FPC/PNS field colors u_i^k mu, their original
material, jump-chain and cross terms remain. Their completed constant
floor is not the passive J_c in R9. A local opposing-log test can cancel
the passive Fisher reserve. R9 may not be imported after dropping
those reactions. Paying their exact difference through the gray-height
history or HHD derivative is a separate open requirement.

The established mechanism here is the exact passive finite-convolution
copy cancellation and its independent revealed-clock averaging. No
unrestricted target resolution is claimed.
