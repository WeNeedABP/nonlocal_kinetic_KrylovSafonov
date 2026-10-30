# Downward finite-cutoff scalarization preserves the linear sharp rate

Date: 2026-10-30. Author: `/root/fixed_cutoff`.
Status: written auxiliary proof; root checked the discounted argument and
corrected its stopping-time step. The unrestricted
target and the cutoff-uniform information limit remain OPEN.

## DLS1. Exact scope and inputs

Use TSC's actual law Q for one fixed sharp exponent alpha. The continuous
field U and initial bit I obey, with e=1-2I and Y=I+e U(t,Z_t),

    Y=Y0+N-A,
    A continuous increasing,   E_Q A_T+E_Q A_T^2<=C alpha,
    dA>=(c0/2) integral |D_w U(t,Z_t)|nu(dw)dt.

Here nu(dw)=|w|^(-d-sigma)dw, 0<sigma<2, c0>0 is fixed, and Q's
predictable even multiplier k lies in [lambda_*,Lambda_*]. The complete
initial tagged law is fixed. TSC and MRP supply the global deterministic
range bound

    dist(U(t,z),[0,1])
      <= C alpha [1+log(2+|z|)](2+|z|)^alpha,

as well as a uniform phase beta moment for some beta>0. Reduce the allowed
upper bound on alpha so that the range envelope and all its uses below
have a fixed spare beta moment. This uses precisely the same restriction
as TSC2; no new hypothesis on the original kernel is imposed.

Fix 0<delta<=1 and choose the LOWER scalar c=lambda_*. Change k only on
E_delta={|w|>delta} to c, through FAS1's positive finite-rate likelihood.
Call the resulting law P_delta. Its initial law is unchanged and its
actual multiplier is k on E_delta's complement and c on E_delta.
All stable moment estimates hold under P_delta with the same structural
upper bound. Define

    r_t(w)=(k_t(w)-c)1_(E_delta)(w)>=0,
    q_delta=(Lambda_*-c) nu(E_delta)
           =(Lambda_*-c)|S^(d-1)| delta^(-sigma)/sigma.

The new point is that, for EACH fixed delta,

    E_(P_delta) A_T <= C_delta alpha,                 (DLS1.1)
    E_(P_delta) A_T^2 <= C_delta alpha,               (DLS1.2)
    sup_(tau<=T) E_(P_delta)|clip(U(tau,Z_tau))-I|
                                      <= C_delta alpha. (DLS1.3)

One can take C_delta<=C exp(C T delta^(-sigma)) after changing fixed
structural constants. This improves the previously recorded sqrt(alpha)
source transfer for this PARTICULAR downward scalar replacement. It is
not a bound uniform in delta and is not asserted for an arbitrary scalar
c inside the ellipticity interval.

### The short proof of the moment transfer

After this note was written, `/root/scalar_defect` observed the direct
likelihood proof, communicated by `/root`: every changed jump ratio is
gamma=c/k<=1. Consequently the literal finite-rate likelihood satisfies

    Z_T=product_(t<=T, Delta V_t in E_delta) gamma_t(Delta V_t)
          exp(integral_0^T integral_(E_delta) (k_t(w)-c)nu(dw)dt)
         <=exp(q_delta T)                              (DLS1.4)

PATHWISE. Thus E_P A_T<=exp(q_delta T)E_Q A_T and
E_P A_T^2<=exp(q_delta T)E_Q A_T^2 directly prove DLS1.1--2.
Applying the same bounded likelihood at each stopped time to TSC's
stopped clipped deficit also gives DLS1.3. The bounded likelihood
likewise transfers all already paid Q clipping-source and jump-energy
expectations with the same factor. No L2 likelihood conversion is
needed for a purely downward change.

Sections DLS2--5 retain the separate discounted-supermartingale proof,
which reconstructs those estimates under the changed law using receiver
overshoots and pays its full new drift. It is mathematically useful as
an independent check, but the simple bound DLS1.4 is the preferred proof
for this finite downward scalarization. The earlier generic FAS L2
rate is not an obstruction to a linear-alpha fixed-cutoff transfer when
the scalar is chosen below all original multipliers.

## DLS2. Actual new-law decomposition and integrability

The finite-cutoff likelihood is true and strictly positive with finite
L2(Q) norm. Its product rule gives, under P_delta,

    Y=Y0+N^P-A+J,
    dJ_t=j_t dt,
    j_t=-integral r_t(w)[Y(t,Z_(t-)+(0,w))-Y_(t-)]nu(dw).
                                                               (DLS2.1)

The tag in the receiving value remains the same initial I. Even pairing
and TSC's intervalwise pathwise domination give

    TV(J;[0,t]) <= ((Lambda_*-c)/c0) A_t.             (DLS2.2)

Initially E_P A_T<infinity follows from Cauchy--Schwarz and FAS1's finite
L2 likelihood; its inferior sqrt(alpha) bound is used only to justify
integrability, never as the final estimate. The deterministic range bound
and the NEW law's stable maximal moment give an integrable supremum of Y.
Thus the localized N^P in (DLS2.1) is class D and a true martingale: its
supremum is bounded by the field supremum plus A_T+TV(J), all integrable.
The exact full field source -A+J is retained.

## DLS3. Receiver overshoots give a one-sided drift bound

Let R_alpha(t,z)=dist(U(t,z),[0,1]). Since I is binary, both negative
overshoots satisfy

    Y(t,z)^- <= R_alpha(t,z),
    (Y(t,z)-1)^+ <= R_alpha(t,z).

Writing rho_t=integral r_t nu<=q_delta in (DLS2.1), and using r>=0,

    j_t =rho_t Y_t-integral r_t(w)Y(t,Z_t+(0,w))nu(dw)
        <= q_delta Y_t + e_t,

    e_t=q_delta R_alpha(t,Z_t)
        +integral r_t(w)R_alpha(t,Z_t+(0,w))nu(dw)>=0. (DLS3.1)

Indeed (rho-q_delta)Y<=q_delta Y^-; that is the only place at which
replacing rho_t by a deterministic upper bound needs a correction.

For a fixed exponent 0<gamma<beta/2 with alpha sufficiently small,
the deterministic range bound gives R_alpha(t,z)<=C alpha(2+|z|)^gamma.
The elementary inequality (2+|z+(0,w)|)^gamma
<=C[(2+|z|)^gamma+|w|^gamma] and gamma<sigma imply

    e_t <= C alpha [1+q_delta]
                          (2+sup_(s<=T)|Z_s|)^gamma,             (DLS3.2)

with the harmless 1 accounting for the integrable large-mark tail. If
Lambda_*=c then r=q_delta=e=0 and the claim is immediate. Otherwise its
fixed positive contrast can be absorbed in C. In particular, under the
NEW stable law,

    ||sup_t R_alpha(t,Z_t)||_L2(P)
       +||integral_0^T e_t dt||_L2(P)
                         <= C(1+q_delta) alpha.       (DLS3.3)

No original-law receiver occupation estimate or original clipping-source
bound has been transferred through a likelihood here.

## DLS4. A discounted supermartingale pays both moments of A

Put q=q_delta and

    S_t=e^(-qt)Y_t-integral_0^t e^(-qs)e_s ds,
    C_t=integral_0^t e^(-qs)dA_s
         +integral_0^t e^(-qs)[qY_s+e_s-j_s]ds.

By (DLS3.1), C is continuous increasing. The exact decomposition is

    S_t=S_0+Ntilde_t-C_t,                             (DLS4.1)

where Ntilde is the discounted true martingale from DLS2. The latter is
class D by the same integrable-supremum argument. Also

    -O <= S_t <= 1+O,
    O=sup_s R_alpha(s,Z_s)+integral_0^T e_s ds,
    ||O||_L2(P)<=C(1+q)alpha,
    E|S_0|<=C alpha.                                 (DLS4.2)

Taking expectations and using S_T>=-O gives

    E C_T<=C(1+q)alpha.                              (DLS4.3)

To obtain a second moment, localize at C hitting an integer and at a
martingale localization. Integration by parts in C S, with C continuous
finite variation, gives

    E C_T^2/2 = E integral_0^T S_t dC_t -E[C_T S_T]
              <= E C_T+2E[C_T O].                   (DLS4.4)

At each bounded localization (DLS4.3) holds with the same constants by
optional sampling. Cauchy--Schwarz in (DLS4.4), followed by its quadratic
inequality and Fatou, gives E C_T^2<=C_delta alpha. Since

    A_T <= exp(qT) C_T,

both (DLS1.1) and (DLS1.2) follow. At a bounded stopping time tau, the
factor exp(q tau) is random and must not be pulled out of the expectation
of the signed S_tau. Instead use S_tau>=-O to obtain pathwise

    exp(q tau)S_tau <= exp(qT)(S_tau+O).

Optional sampling gives E S_tau<=E S_0, and therefore

    E Y_tau <= exp(qT)[E|Y0|+E O+E integral_0^T e_s ds]
              <= C_delta alpha.

Clipping changes Y by at most R_alpha(t,Z_t), so this proves (DLS1.3)
for every bounded stopping time, including the actual finite-channel
receiver times used by OLU.

## DLS5. Full source, energy, and the unchanged cutoff barrier

By (DLS2.2) and DLS1, the true source B=-A+J of Y satisfies

    E_P TV(B)<=C_delta alpha,
    E_P TV(B)^2<=C_delta alpha.                      (DLS5.1)

The continuous source can be retained in Tanaka's formula for the clipped
field. Its two convex overshoot compensators are bounded in expectation
by terminal/initial overshoot plus E TV(B); thus the clipped continuous
BV source costs at most C_delta alpha. The corrected field martingale
has terminal L2 distance C_delta alpha from the initial bit, by DLS1.2,
the new-law overshoot L2 bound, and the bounded clipped deficit DLS1.3.
Consequently its full bracket and the actual field jump energy are at
most C_delta alpha. All these are estimates on P_delta itself.

OLU's fixed-cap receiver proof can therefore be rerun directly under
P_delta. For each fixed delta it retains the ORIGINAL alpha-scale
classifier denominator and yields

    Risk_(alpha,delta)(exp(-s))
        <= C_delta [ell(s)/s]^theta0,
    s>=S_delta, alpha s<=1+sigma,                    (DLS5.2)

with ell(s)=1+log(2+s)/log(e+log(2+s)) and
theta0=beta/(d+sigma+beta). Fixed-delta tag transfer was already proved
by FAS4; this proof strengthens its finite-alpha source and martingale
interface, rather than claiming that tag retention itself is new.

The constants C_delta still grow exponentially in delta^(-sigma).
This argument does NOT supply a uniform fixed-s risk bound on a diagonal
delta->0. A vanishing expected source is again weaker than an alpha-rate
bound uniform in the cutoff. Scalar smooth-test limits still do not
automatically retain the bit. The exact remaining fixed-cutoff
communication/tag-exclusion theorem is unchanged.

## Sources and mathematical distinction

- TSC: ../2026-10-29-window/binary_two_sided_sign_curvature_reduction.md,
  blob 1e1aabb824239c92006303a1ae982093520012d7, especially TSC2--4.
- FAS: ../2026-10-29-window/coupling_finite_annulus_scalarization_rate_gate.md,
  blob 0235351bbb0dbf7114c29642635ade30c0b118bc, FAS1--4.
- MRP: ../../sharp_profile_relaxed_martingale_realization_20261027a.md,
  blob 24bf43568433987c8b6f000bae1ca60d227d8b25, MRP1--6.
- OLU: ../2026-10-29-window/binary_original_law_spatial_tag_upgrade.md,
  blob dff516979027fa63cb85d0d789f7e5fd17514f06, OLU1--4.

The decisive additional choice is c=lambda_* and hence r>=0. It lets
the receiving part be bounded above by actual receiver OVERSHOOTS, which
are paid by a deterministic field bound under every uniformly stable
new law. A generic signed replacement lacks this one-sided inequality.
