# The Student scale derivative is paid by an information gap

Date: 2026-11-09 UTC. Author: `/root`.
Abbreviation: SIG.
Status: **exact observation identity and a finite-floor coercive ledger;
independent audit requested.** A critical actual-law terminal extension
is a separate input for the final native-pressure consequence. The
original current and signed spatial transport are not bounded here.

## 1. A scale derivative sees only information lost by the channel

Let (Z,I) have any probability law, with binary I, and add independent
velocity noise W_H of Student density

    p_H(w)=c H^(-d)(1+|w|^2/H^2)^(-(d+sigma+2)/2).

Write b_0(Z)=E[I|Z], B_H(O)=E[I|O] for O=Z+(0,W_H), and let
r_0,r_H denote their binary Bayes risks. The common-channel identity is

    Delta_H=r_H-r_0
             =E[(b_0(Z)-B_H(Z+(0,W_H)))^2]>=0.           (SIG1)

At fixed input law, the exact derivative is

    partial_H r_H
       =int Law(Z)(dz) int partial_H p_H(w)
                   [b_0(z)-B_H(z+(0,w))]^2 dw.          (SIG2)

In particular

    |H partial_H r_H|<=C_* Delta_H,
                     C_*=max(d,sigma+2).                (SIG3)

Here is a proof keeping the input/output distinction. Differentiate
the expected squared prediction error using its optimizing posterior.
Terms differentiating B_H have zero conditional expectation at the
OUTPUT. In the remaining kernel derivative, expand I-B_H as
(I-b_0(Z))+(b_0(Z)-B_H). The cross term vanishes conditional on the
INPUT and its independent noise. The squared first term integrates
to zero against partial_H p_H because that derivative has mass zero.
This proves SIG2. The same expansion without differentiation proves
SIG1 by conditional orthogonality.

All differentiations are justified by the explicit relative score

    H partial_H log p_H(w)
       =-d+(d+sigma+2)|w|^2/(H^2+|w|^2)
                         in [-d,sigma+2].               (SIG4)

For positive ordinary output densities, their relative derivatives
and that of their posterior are bounded by C/H on compact positive
H intervals. Dominated differentiation gives the asserted envelope
identity. A singular input can be disintegrated or approximated;
only bounded conditional probabilities and the independent kernel
are used. No first velocity moment is needed for SIG1--3.

The same proof applies to any differentiable common probability
channel with |partial_H p_H|<=c(H)p_H, with c(H)Delta_H on the
right side. It does not apply to an arbitrary Gaussian width score
without such a bound. SIG3 concerns the INFORMATION GAP rather than
the entire risk; the distinction is essential in the source ledger.

## 2. The actual source before and after one observation

Work first on a positive copy-floor interval of one fixed diagonal
L=t+tau. Retain the actual complete SCS row q, its original-row part
k, its immutable tag, and its exact h source, with multiplier omega.
All earlier physical histories are fixed by L. Let rho_0 be the
genuine joint-copy population and set

    rho_1=rho_0*_v p_H,
    rho_2=rho_1*_v p_H,
    r_j=Risk(rho_j),
    Delta_0=r_1-r_0>=0,       Delta_1=r_2-r_1>=0.        (SIG5)

Let G_0 be the normalized TRUE h birth from the same actual weighted
prior, and put G_1=G_0*_v p_H. SCS gives componentwise

    (1-delta)rho_1,i<=G_0,i<=(1+delta)rho_1,i,
    delta=kappa/f<=1/2.

Common convolution therefore gives the SAME comparison of G_1 with
rho_2. If b_j is the posterior of rho_j and beta_j that of G_j, let

    R_j=int G_j(b_j-beta_j)^2,             j=0,1.

The two exact source contributions and their upper bounds are

    S_j=omega f[r_j-Err_(G_j)(b_j)],
    S_j<=omega kappa r_j
             -omega(f-kappa)Delta_j-omega f R_j,
                                             j=0,1.     (SIG6)

There is no identification of G_1 with a new physical source. It is
the observation of the SAME true birth. The second gap is r_2-r_1,
not r_1-r_0, and both receiving refits are retained.

## 3. A combined information functional pays the changing scale

Allow H=H(tau), locally absolutely continuous and positive. Let
T_k^j be the ORIGINAL-row copied residual collision current after j
Student observations, including the fixed additive-copy subtraction.
Let W_1 be STP's actual signed spatial transport covariance after one
observation. With D=partial_t-partial_tau, the exact equations are

    D E(rho_0)=T_k^0+S_0,
    D E(rho_1)=T_k^1+S_1+W_1+H'(tau)partial_H r_1.      (SIG7)

The H derivative is at fixed input rho_0. Its sign is positive in
SIG7 because D contains -partial_tau and E=tag mass minus risk.
All protocol dependence of the actual input is already in T_k^j
and S_j. At fixed L no earlier-history reselection derivative is
introduced.

For a fixed weight c>0, define

    E_*=E(rho_0)+c E(rho_1),
    r_*=r_0+c r_1,
    C_*=T_k^0+c T_k^1+c W_1.                            (SIG8)

To avoid confusing the last symbol with the kernel constant, write
C_score=max(d,sigma+2) in the following bound. SIG3 and SIG6--7 give

    D E_* <= C_*+omega kappa r_*
       -[omega(f-kappa)-c C_score |H'|/H]Delta_0
       -c omega(f-kappa)Delta_1
       -omega f(R_0+c R_1).                             (SIG9)

This is the complete combined source/scale ledger. In particular,
if

    c C_score |H'|/H <= omega(f-kappa)/2,                (SIG10)

the changing observation scale is paid by half of the first true
source gap. Half that gap, the entire second gap, and both true
receiving refits remain nonnegative coercive terms.

The convention in SIG7 is IMPORTANT: the source is added to the
ORIGINAL-row current T_k. In a complete-row convention
T_q^j=T_k^j+S_j, it must not be added again.

## 4. The critical protocol supplies the coefficient required for absorption

On a fine interval 0<tau<=tau_* choose

    H(tau)^sigma=beta tau,
    f(tau)=c_*/(beta tau),
    omega(tau)=omega_0>0,
    R_core(tau)=H(tau)/[B_0 log(e/tau)^p],
    kappa/f<=delta_0 log(e/tau)^(-a),
                    a=p(2-sigma)>1, delta_0<=1/2.       (SIG11)

These are the SCS algebraic scale relations with a fixed sufficiently
small source amplitude c_* and sufficiently large B_0. The ratio
R_core/H fixes the structural row bounds independently of beta.
The scale term is

    |H'|/H=1/(sigma tau),
    omega(f-kappa)>=omega_0 c_*/(2 beta tau).

Thus SIG10 holds whenever, for example,

    beta<=omega_0 c_* sigma/(4c C_score).                (SIG12)

The positive information clock is finite:

    int_0^(tau_*) omega kappa d tau
       <=(omega_0 c_* delta_0/beta)
                   int_0^(tau_*) d tau/[tau log(e/tau)^a]
       <infinity.                                      (SIG13)

At the same time the source gap and refit have a critical 1/tau
coefficient. The quadratic likelihood clock is now infinite, so the
terminal law cannot be justified by VSC's terminal L2 density.
The finite-floor identities above remain ordinary exact identities.
A separate consistent-law/terminal-path extension is needed if
SIG9 is used all the way to zero copy.

On a fixed coarse interval away from zero, a source cutoff or a
different H extension produces a finite additional scale cost by
SIG3 and Delta_0<=1/4. No missing coarse face or cutoff derivative
is set to zero without including that finite cost.

## 5. Conditional native pressure and the remaining obligation

Suppose the critical finite-floor laws have been extended to their
actual terminal paths, with the direct native field budget, a
measurable family in L, the original coarse population, and the
true moving fine strip all retained. For each fixed alpha, both
observations then approach the same actual terminal phase because
H(tau) tends to zero. The fine combined risk is O(alpha), while the
coarse risk has a fixed positive floor. These are input requirements
here, not consequences of an unavailable terminal likelihood.

Along t=L-tau one has d_tau r_*=D E_*. Integrating SIG9 divided by
r_*+eta and using SIG10 gives

    int C_* /(r_*+eta) d tau
      >=log[(r_*,coarse+eta)/(r_*,fine+eta)]
            -int omega kappa d tau
            +int K_coerc/(r_*+eta)d tau,                (SIG14)

where

    K_coerc=omega(f-kappa)Delta_0/2
              +c omega(f-kappa)Delta_1+omega f(R_0+cR_1).

Any fixed compact coarse-scale cost is added to the finite constant.
Averaging the actual fine/coarse strips and taking eta=alpha^theta,
0<theta<1, gives the usual theta log(1/alpha) lower pressure plus
these retained coercive integrals, under the stated terminal inputs.

The original current T_k^0 and W_1 are still in C_*. SIG does not
bound them from above. Its advance is narrower and exact: the
previously unaccounted changing Student scale is absorbed at a
critical source rate while retaining both observation-level refits.
The unrestricted target remains unresolved.

Frozen inputs: SCS `176e26ec590b4dd831d8177e4dd8cd16b7e81a69`;
STP `4e9be74162b202664b30ab3cc0cda9405ffb64a2`;
VSC `a17ac2810883eba6b28662007a690e74e66a2593`.
