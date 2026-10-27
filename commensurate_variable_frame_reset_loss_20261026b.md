# Variable read windows on a common phase quotient still pay reset loss

Date: 2026-10-26. Author: `/root/clock_hessian`.
Status: proved extension of the specified correlated-code architecture; independent audit requested.
Inputs read in full: RFJ, `rotating_frame_joint_code_read_loss_20261026b.md`, 48d1730f2e742cc709dbe89781b7d8ec8fd6e633; MRR, `moving_resonance_riesz_reset_budget_20261026b.md`, 1ce481fe745790989402bd066086f72cf08ea47b; JRC, `correlated_joint_riesz_code_reset_obstruction_20261026b.md`, d857d21084d4e31646cac5f35e153e2a8e6352ae.
The new point is to distinguish approximation of the FULL global quotient law by a pulled-back local density from approximation of its local marginal alone. The former permits noninvertible coordinate coverings without restoring hidden fine-cell information.

## CVF1. Geometry and exact hypothesis

Work in the scalar actual kinetic process X'=-V with the original even stable bounds. Both label-conditioned laws start at age zero with the SAME deterministic velocity v0 and arbitrary positions. Permit an arbitrary write of length S. Divide a read interval [S,S+T] into finitely many arbitrary windows I_j=[r_j,r_(j+1)] of positive lengths tau_j. Each has a spatial scale a_j>0. Define local free phases

    U_j=[X+(r-r_j)V]/a_j,
    W_j=[X+(r-r_(j+1))V]/a_j                 mod 2pi.

Assume there is ONE fixed global free-frame quotient

    Z=((X+rV)/a_0,(X+(r-T_0)V)/a_0)          mod 2pi,
                    a_0,T_0>0,

such that every local frame is Z_j=A_j Z modulo 2pi, where A_j is an integer 2-by-2 matrix with nonzero determinant. Explicitly

    A_j=(a_0/a_j) [[1-r_j/T_0,r_j/T_0],
                  [1-r_(j+1)/T_0,r_(j+1)/T_0]],
    det A_j=(a_0/a_j)^2 tau_j/T_0>0.

Its entries must be integers; rational commensurate schedules provide many examples. A_j need not be unimodular. It induces a surjective finite covering of the torus and pushes normalized Haar measure to Haar measure.

During the read, require the original kernel to be a function of time, Z, and increment w, so that the GLOBAL UNSTOPPED quotient is one common Markov evolution admitting the actual finite-reset decomposition. Coefficients depending only on the local Z_j satisfy this requirement. No physical killing is introduced here.

During the central third C_j of each window assume the FULL global law of either branch is within delta TV of

    p_(±,j)(r,A_j z) dz_Haar.                    (CVF1)

Here p_(±,j) are either the paired axial products of JRC, or the paired oriented vector products of MRR, with common amplitude eta in (0,1/4] and first frequency/norm at least n_*. In the vector case the orientation array is fixed within each window, while phases may vary; arrays may change arbitrarily at boundaries. In the axial case the admissible finite changes allowed in RFJ remain allowed. Frequency counts can vary. This is stronger than closeness of the pushforward marginal by A_j.

Let D(r) be TV of the two FULL global phase laws and assume D(S+T)>=1-e. Put q=2delta+C eta/n_* for axial products, and q=2delta+C eta/sqrt(n_*) for vector products. In the latter case take n_*>4 and delta<=1/16; in the former take delta<1/2. Suppose e+q<=1/2.

Then

    e>=c T/(S+T),                               (CVF2)

with a structural c>0 independent of window number, lengths, scales, integer covering degrees, and frequency counts. Hidden unwrapped physical-cell information is not claimed to be controlled.

## CVF2. A ledger with changing finite reset rates

On I_j choose the actual original uniform increment component on [P_j,2P_j],

    P_j=2pi a_j/tau_j,
    gamma_j=lambda 2^(-1-sigma)P_j^(-sigma).

This is a deterministic finite piecewise-constant reset rate gamma(r); its reset kernel R_r also changes at the boundaries. Removing this finite component with the proper compensation leaves the original residual Markov law. All microscopic original jumps remain.

MRR1's proof extends to this setting and gives

    D(s)-D(t)>=integral_s^t gamma(r)[D(r)-D_R(r)]dr,
    D_R(r)=TV(mu_+(r)R_r,mu_-(r)R_r).             (CVF3)

For completeness, the last-reset formula on [a,b] contains weight gamma(r) exp(-integral_r^b gamma). The no-reset weight is exp(-integral_a^b gamma). Since D is nonincreasing and D_R<=D, the lower bound for D(a)-D(b) is at least exp(-||gamma||_infinity h) times integral_a^b gamma(r)(D(r)-D_R(r))dr when b-a<=h. Telescope a partition and let h decrease to zero. The finitely many positive finite gamma_j make ||gamma||_infinity finite. No derivative of TV is assumed.

The pullback assumption permits the original reset to be estimated on the FULL quotient. Indeed translations by a global jump increment commute with the linear torus map A_j, so

    R_r[p(A_j z)]=(R_(r,local) p)(A_j z).

For a finite covering, Haar integration of any function of A_j z equals its local Haar integral. Thus its full L2 norm, L1 norm and distance from Haar agree with their local counterparts. Reset contraction also preserves the delta approximation in (CVF1). JRC gives D_R<=q at every central age in the axial case. MRR gives average_(C_j) D_R<=q in the vector case, since the local normalized time traverses the full central third; the factor tau_j cancels in the average.

Because gamma_j is constant on I_j, D(r)>=1-e, and D-D_R is nonnegative everywhere, (CVF3) implies

    e>=sum_j gamma_j integral_(C_j)(D-D_R)dr
      >=(1-e-q) sum_j gamma_j tau_j/3
      >=(1/6) sum_j gamma_j tau_j.                (CVF4)

## CVF3. Actual velocity confinement bounds every reset rate below

By the original full-kernel maximal estimate, a structural A can be chosen so that each branch obeys

    P(sup_(r<=S+T)|V_r-v0|>R)<=1/4,
    R=A(S+T)^(1/sigma).

At every admitted central age, pushforward by A_j turns (CVF1) into a delta-close local product law, since A_j preserves Haar measure in the pushforward sense. In physical variables

    U_j-W_j=tau_j V_r/a_j mod2pi.

For axial products this difference angle is exactly Haar before the delta approximation. If (tau_j/a_j)R<=pi/4, the actual angle lies with probability at least 3/4 in an arc of Haar mass at most 1/4, contradicting delta<1/2. Thus tau_j/a_j>=c/R.

For vector products, the first difference Fourier coefficient at (1,-1) vanishes because every nonzero support mode has norm at least 3n_*/4>sqrt(2). Consequently the actual expectation of exp(i tau_j V_r/a_j) has modulus at most 2delta. If (tau_j/a_j)R<=pi/6, rotating by the deterministic phase tau_j v0/a_j gives real part at least (3/4)cos(pi/6)-1/4>0.39, contradicting delta<=1/16. This again gives tau_j/a_j>=c/R.

Each C_j has positive length and the approximation holds almost everywhere there, so at least one such age exists in every window. We therefore have for EVERY j

    gamma_j>=c (tau_j/a_j)^sigma>=c/(S+T).

Substitute in (CVF4) and use sum_j tau_j=T to obtain (CVF2).

## CVF4. Consequence and precise remaining freedom

If the terminal FULL global laws are also delta-close to a pulled-back paired product with at least N_* digits, the corresponding deterministic classification statistic is a function of A_j z and has the same Haar moments as the local product. Thus one may take e<=C/(eta^2 N_*)+2delta, yielding

    1/(eta^2 N_*)+delta>=c T/(S+T).

The result allows unequal windows, varying spatial scales, and coverings of arbitrarily large degree. The conclusion requires approximation of the full global law by the pulled-back local density. That approximation rules out additional information in the finer quotient fibers. Merely knowing that both local pushforward laws have the product form is insufficient: the full law can contain a distinct label-dependent distribution within each covering fiber, and the reset estimate on the local marginal then does not erase that information.

This is a specified architecture extension, not a proof for arbitrary changes of scale, irrational/incommensurate frames, nonperiodic lift-memory policies, stopping that destroys the quotient, or general full-phase decoders. It uses the same physical clock and actual original jump law throughout and permits repeated exits and recovery relative to decoder sets.

Provenance: RFJ established the equal-window unimodular case. The present author observed that integer covering maps suffice if the FULL global density is a local pullback, and then combined a time-dependent-rate version of MRR's ledger with RFJ's whole-history velocity confinement. No change to RFJ's frozen source is made.
