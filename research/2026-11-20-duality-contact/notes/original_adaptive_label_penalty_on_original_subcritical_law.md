# ASL35 — An adaptive-label convex-envelope ledger on the given original law

20 November 2026. Author: `/root/original_law`.
**New auxiliary theorem for 0<sigma<1; independent audit requested.**
The algebraic composition lemma is valid at every stable order when its
terms are defined. The direct original-law calculus below uses sigma<1.
The unrestricted target remains open.

Inputs: LSP35 `8b6facc10880fe5961a009ff10333741f638b430`,
OAC35 `ba7a51ce6a7c8c6ace436fb301994cddeb1bc58a`,
FBL35 `8d201a746e3f0ce1514e51191638212a3dd3bbf5`.
This note uses original information at the ACTUAL CENTER as well as at
the genuine contact atoms. It never changes the given original law.

## A1. Scope and the single self-target value

Assume LSP's global bounded classical pair F,ell and the SAME original
even row k, with

    0<=F,       0<=ell<=1,
    (D+L_k)F<=A-B,
    |(D+L_k)ell|<=a+epsilon B,
    Gamma_k(ell)<=epsilon B,          B>=0.              (A1)

Retain LSP's finite-stage regularity and global velocity bounds.
Let q be its transported linear-minus-logarithmic penalty, including
the fixed q_L variant of FBL. Its global recession gives a finite
phase Lipschitz constant L_q for every K_h below, independent of
kappa and h.

For ANY target h in [0,1], define

    Gamma_kappa(t,z,h)
      =inf_(mu probability, E_mu a=z) {
             E_mu[q(t,a)+F(t,a)]
                         +(kappa/2)[E_mu ell(t,a)-h]^2},
    K_h=Gamma_kappa(.,.,h)-q,
    b(t,z,h)=E_mu ell.                                  (A2)

The geometry and attainment proof in LSP applies to every h in [0,1].
The endpoint sign LSP L8 is not used here. The mean b is unique.
At a fixed (t,z), A2 is the ordinary Moreau envelope, in h, of the
closed convex cost with prescribed phase mean and label mean. Hence

    partial_h Gamma_kappa=kappa(h-b)=-eta,
    eta=kappa(b-h),
    0<=partial_h b<=1 in the monotone Lipschitz sense,
    |partial_h Gamma(h')-partial_h Gamma(h)|
                                         <=kappa|h'-h|. (A3)

In particular b is one-Lipschitz in h. These are exact convex
variational statements, not bounds on an arbitrary contact selector.

Now evaluate the target at the actual original center label:

    H_kappa(t,z)=K_(ell(t,z))(t,z),
    beta_kappa(t,z)=b(t,z,ell(t,z)).                     (A4)

The point-mass competitor at z gives

    0<=H_kappa<=F,
    (kappa/2)|beta_kappa-ell|^2<=H_kappa<=F.             (A5)

Thus this is ONE state function, and its label approximation is
faithful to the actual original source. No common decoder is asserted
for the two separate fixed-target functions from LSP.

Let Z be a GIVEN honest full original kinetic law with row k,
X'=epsilon_0 V, and no additional diffusion or drift. Stop it at a
bounded honest tau<=T, before leaving a fixed sending compact U or
the region F<=M. The true jump-exit values are retained. Write

    Q_0=E F(0,Z_0)+A T.

The original nonnegative source inequality gives

    E F(tau,Z_tau)+E integral_0^tau B(t,Z_t)dt<=Q_0.    (A6)

No absolute continuity of the original phase occupation is assumed.

## A2. Exact frozen-target gap and adaptive composition

Fix a source (t,z), put h=ell(t,z), and choose an optimal array
(theta_l,a_l) in A2. It has at most N=2d+2 atoms. Set

    B_mu=sum_l theta_l B(t,a_l),
    E_mu=sum_l theta_l^2 Gamma_(k_l)(ell)(t,a_l)
                                                  <=epsilon B_mu,
    k_hat(u)=sum_l theta_l^sigma k_l(u/theta_l),
    lambda_*<=k_hat<=Lambda_*,
    rho=Lambda/lambda_* .                              (A7)

Here k_l is the original row at the original atom a_l, while the
original center row is k_o(u)=k(t,z,u). All receivers are retained.

For a center mark u=theta_l w, let

    d_l=theta_l Delta_w ell(t,a_l),
    b_r^h=b(t,z+(0,u),h),
    S_l^h=b_r^h-(b+d_l).

Let G_l^h be the FULL literal one-atom receiving gap for the
FROZEN target h. LSP's strong convexity gives

    G_l^h>=(kappa/2)|S_l^h|^2.                         (A8)

The adaptive target increment at the actual center is

    e_u=ell(t,z+(0,u))-ell(t,z).

Define its composition remainder

    T_u=K_(h+e_u)(t,z+(0,u))-K_h(t,z+(0,u))+eta e_u.    (A9)

The upper quadratic remainder in A3 gives

    T_u<=(eta-eta_r)e_u+(kappa/2)e_u^2,
    eta_r=kappa(b_r^h-h),
    eta_r-eta=kappa(d_l+S_l^h).

Therefore, for every delta>0,

    T_u<=delta G_l^h+(kappa/2)d_l^2
                           +kappa[1+1/(2delta)]e_u^2.  (A10)

The receiving gap, not an assumed pointwise equality of labels, pays
the cross term. This estimate is valid for EVERY original atom index.

Average A10 with the exact conditional atom probabilities

    pi_l(u)=theta_l^sigma k_l(u/theta_l)/k_hat(u)

and integrate against the ORIGINAL center row k_o. Since
k_o/k_hat<=rho,

    integral T_u k_o(u)nu(du)
       <=delta rho sum_l integral G_l^h k_l nu
            +(kappa rho/2)E_mu
            +kappa[1+1/(2delta)]Gamma_(k_o)(ell)(t,z).  (A11)

Every term is on its displayed original source/receiver carrier.

## A3. The actual original-center source inequality

The upper free-flow Dini derivative obtained by transporting a fixed
optimal array gives the frozen-target source calculation. On composing
h=ell(t,z), the additional material term is -eta D ell(t,z).
Combining this with the original center generator in A9 makes the
center source EXACTLY -eta(D+L_(k_o))ell. There is no remaining
unpriced L_(k_hat)ell-L_(k_o)ell term.

The only operator mismatch left is the frozen-target PHASE mismatch

    R_mu=(L_(k_o)-L_(k_hat))K_h(t,z).                   (A12)

Choose delta=1/(2rho), and assume

    kappa epsilon<=1/(3+rho).                          (A13)

Using A1, A7, and A11 gives

    D_flow^+ H_kappa+L_(k_o)H_kappa
       <=A+2kappa a+P_q+(2+rho)kappa epsilon B(t,z)
             +R_mu
             -(1/2)B_mu
             -(1/2)sum_l integral G_l^h k_l nu.        (A14)

For the atom birth, the exact pre-absorption coefficient is

    1-kappa epsilon-(kappa epsilon/2)
                         -(kappa rho epsilon/2)
           =1-[(3+rho)/2]kappa epsilon>=1/2.

For the receiving gap, delta rho=1/2. This checks both constants
in A14. The source allowances at atoms and center account for the
two kappa a terms.

One may select a measurable optimal array minimizing the continuous
lower cost

    c_kappa(t,z)=min_mu [
          (1/2)B_mu+(lambda/2)sum_l integral G_l^h nu],
    h=ell(t,z).                                       (A15)

The same finite-stage compactness, gap continuity, and padding
conventions as LSP apply. The original rough row is not used as an
unjustified continuous minimization weight.

## A4. The frozen phase-row mismatch is paid when sigma<1

Every fixed-target K_h is nonnegative and globally L_q-Lipschitz,
uniformly in kappa,h. Thus

    integral_(|u|<=1)|delta_u^2 K_h|nu(du)
                               <=C_d L_q/(1-sigma).    (A16)

At a source with h=ell(t,z), the point-mass competitors give

    K_h(t,z)<=F(t,z),
    K_h(t,z+(0,u))
       <=F(t,z+(0,u))+(kappa/2)|e_u|^2.                 (A17)

For |u|>1, use nonnegativity to bound the absolute second difference
by the two receiving values plus twice the source value. Comparing
the constant stable measure to k_o nu by k_o>=lambda yields, on the
given law,

    E integral_0^tau |R_mu|dt
      <=C_[d,sigma,lambda,Lambda,N] [
          L_q T+M T+Q_0+kappa epsilon Q_0].             (A18)

Here is the full receiving-height accounting in A18. The intensity
of original jumps with |u|>1 is at most C Lambda. At every such jump
strictly before tau, F at the receiver is at most M. A possible last
jump across the stopping boundary has its actual value F(tau,Z_tau).
Consequently

    E sum_(s<=tau, |Delta V_s|>1) F(s,Z_s)
       <=M E N_(>1)(tau)+E F(tau,Z_tau)
       <=C M T+Q_0.                                   (A19)

Positive compensation prices the corresponding complete receiving
integral. The squared label receiver term in A17 is paid by the
FULL original center energy in A1 and A6, at cost
kappa epsilon Q_0. This is an overshoot argument on the original
law, not an incoming density estimate.

The bound is independent of the global finite-stage height bound
and of kappa, apart from the displayed kappa epsilon. It does not
silently discard a large original receiver.

## A5. A legal chain rule on this possibly singular original law

For sigma<1 the original small jumps have finite total variation on
a finite horizon. With the prescribed zero symmetric-truncation drift,
V has only a pure-jump finite-variation part, and X has the original
absolutely continuous kinetic derivative. Thus the path (t,Z_t) is
special bounded variation: it has no continuous singular variation.

At a fixed classical stage, H_kappa is locally Lipschitz in time and
phase. On any compact containing the stopped path its composition
has variation bounded by C dt+C|DZ|. Therefore the composition also
has no Cantor part. Its jump part is the literal full jump difference.

At almost every time the path is differentiable with derivative BZ_t.
The absolutely continuous derivative of the composition is bounded
by the upper free-flow Dini derivative of H_kappa at that source:
the difference between the true short path displacement and the
free-flow displacement is o(h), and the phase Lipschitz bound pays
that difference.

Crucially, A14 uses an upper Dini inequality at EVERY source. It comes
from a fixed active smooth competitor, before any a.e. time
differentiation or selector derivative. Hence the preceding argument
does not read a merely Lebesgue-a.e. phase identity on a singular law.

The resulting pathwise upper chain inequality, followed by the
original jump compensator, proves the stopped source estimate.
Small jump differences are absolutely integrable at this stage.
Large jumps are finite in number; A19 supplies the uniform receiving
integrability. Nonnegative contact costs may first be truncated and
then passed by monotone convergence. This leaves the original
martingale solution unchanged.

## A6. The original-law height, gap, label, and receiver ledger

Since H_kappa<=F and the sending F<=M, OAC's combined full-tail
penalty is bounded on the sending compact by a fixed number P_M.
Combining A6, A14, and A18 gives

    E H_kappa(tau,Z_tau)
       +E integral_0^tau c_kappa(t,Z_t)dt
                         <=mathcal B_M,                (A20)

where one may take

    mathcal B_M
       =C[(1+kappa epsilon)Q_0
                     +(A+kappa a+P_M+L_q+M)T].         (A21)

The constant is independent of kappa and the original stage.
All original atom births and fixed-target receiving gaps in A15 are
therefore paid on the GIVEN original phase law. There is no auxiliary
center-row law in A20.

At each actual original jump attach the atom mark pi_l from A11.
Positive compensation gives

    E sum G_selected^h<=C mathcal B_M,
    E sum |d_selected|^2<=C epsilon mathcal B_M,
    E sum |S_selected^h|^2<=C mathcal B_M/kappa.         (A22)

The actual adaptive post-jump mean is b(t,z+u,h+e_u).
Its difference from the frozen-target receiver mean is at most |e_u|
by A3. Therefore

    E sum_(s<=tau)|Delta beta_kappa(s,Z_s)|^2
       <=C[(epsilon+1/kappa)mathcal B_M+epsilon Q_0].    (A23)

This is the jump work of the SINGLE self-target state function.
It includes the actual center-label target change, fixed-target
reselection, literal original atom increment, and the true jump exit.

Finally A5 and the original F supermartingale yield

    E|beta_kappa(t wedge tau,Z_(t wedge tau))
                       -ell(t wedge tau,Z_(t wedge tau))|^2
                                                <=2Q_0/kappa, (A24)

and the corresponding maximal-probability bound
C Q_0/(kappa r^2). The latter follows by stopping the nonnegative F
supermartingale at the first value exceeding kappa r^2/2; its original
constant source allowance is retained.

For a native instantiation with epsilon=O(alpha) and
a=O(alpha)+o_j(1), take the finite-stage limits in their declared
order and then kappa->infinity with kappa alpha->0 and
kappa o_j(1)->0. At fixed M and sending compact, A23--A24 give
vanishing original-law jump work and actual source-label error.

## A7. Exact remaining obligation

The construction uses original information at centers and at genuine
atoms, and pays actual reselection without replacing the original law.
That is stronger than a two-auxiliary-law label retention statement.

Nevertheless composition with h=ell(t,z) can retain the original phase
irregularity. Joint regularity of b(t,z,h) does not automatically give
a uniform phase regularity bound for beta_kappa(t,z)=b(t,z,ell(t,z)).
Nor does a phase barycenter identify an individual original atom.
No full-phase communication, density theorem, or target Holder
estimate is claimed.

For sigma>=1, A10--A14 remain the relevant exact algebra, but A16
diverges and the SBV proof no longer applies. A separately priced
phase Moreau regularization and an honest original-occupation
time-calculus argument are required. Those are explicit further
tasks, not covered by this subcritical theorem.
