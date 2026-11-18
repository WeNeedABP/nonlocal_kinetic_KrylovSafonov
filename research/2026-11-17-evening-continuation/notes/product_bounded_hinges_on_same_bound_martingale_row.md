# Bounded shifted hinges on the continuous same-bound near-martingale row

Date: 2026-11-18 UTC. Author: /root/product_current.
Identifier: **MBH28**, version 1.
Status: an exact auxiliary reuse of the audited GEC row, with a bounded terminal-martingale repair. No Gaussian live-current closure or target conclusion is claimed.

## 1. The actual row is already available

GEC27 v1 Section 6, candidate blob

    7adf0764a24d1fc4ee58d9aa92308c91dd8d2b50,

and its matching independent audit

    abc62cd66bbd85e3256911a916c2abb0bc53ad0a

provide a continuous full-mark row in the ORIGINAL interval [lambda,Lambda]. Their exact local paths are:

- ../../2026-11-17-morning-continuation/notes/audit_pressure_gaussian_exact_score_clock_and_averaged_gray_exits.md
- ../../2026-11-17-morning-continuation/audits/joint_current_audit_exact_gaussian_clock_and_averaged_gray_exits.md

The author re-read the complete row construction and the matching audit before this reuse. This is not a claim that CPB's algebraic comparison row itself has a preferred law.

For completeness, write m=(Lambda+lambda)/2, c=(Lambda-lambda)/2, D=delta_w^2 W_j, r_0=min(|w|^2,1), and

    A_eps=(1/2)int D psi(D/[eps_j r_0])nu(dw),
    N=-T W_j-m L_1 W_j,
    b_j=clip(N/[c A_eps+eps_j],-1,1),
    q_j=m+c b_j psi(D/[eps_j r_0]),                    (MBH1)

with psi(z)=z/sqrt(1+z^2) and eps_j>0 tending to zero. The denominator is positive. Fixed-j second-difference and full-tail dominators imply continuity of this row at every nonzero mark. It is even in w and belongs to [lambda,Lambda]. The pointwise classical Pucci inclusion gives

    |T W_j+L_(q_j)W_j|<=eta_j,
    eta_j=h_j+C eps_j ->0                             (MBH2)

on the growing classical box. GEC constructs an ACTUAL law from the prescribed compact tagged initial mixture by an additive lambda-stable baseline, finite-annulus interlacing, tightness, and continuous-generator passage. No Markov uniqueness or raw Borel martingale-problem realization is imported.

Thus W_j has a uniformly vanishing raw drift under this declared law at fixed alpha. The original immutable bit and initial mixture are unchanged. CPB/OHR's separate absolute paired-curvature and absolute transport estimates are NOT transferred.

## 2. The BSH inside-shift and true receiving cutoff apply to this law

Fix one finite physical strip [0,H] before choosing observation horizons. Use BSH's kinetic box U_j, kinetic cutoff C_j, and the deterministic smooth range barrier B_alpha. Their maximal estimates require only the uniform row upper bound, so they apply directly to MBH1. Choose the decreasing-time correction large enough that, for the actual MBH row,

    B_j>=dist(W_j,[0,1])+alpha,
    (T+L_(q_j)) B_j<=-eta_j                           (MBH3)

before the true kinetic-box exit tau_j. Also retain

    E sup_(t<=H) B_j(t,Z_t)<=C_H alpha+o_j(1),
    B_j(tau_j,Z_tau_j)>=2M_j                          (MBH4)

at every true receiver, including a continuous position exit. These follow by the exact same kinetic cutoff estimates as BSH, with eta_j in place of its selector residual. In particular the time term pays C_H alpha, the cutoff drift O(M_j R^(-sigma)), and eta_j. The range and cutoff terms are not erased.

Define

    a_0=(delta-W_j-B_j)_+,
    a_1=(W_j-1-B_j+delta)_+, 0<delta<1/3.              (MBH5)

On an active branch the drift is respectively minus or plus the raw residual in MBH2, minus the drift of B_j. It is nonnegative by MBH3. At an inactive sender the convex receiving remainder is nonnegative. Fixed-j convex approximation or Tanaka therefore gives

    0<=a_i<=delta, a_0 a_1=0,
    b a_i>=0,                                        (MBH6)

with the full original marks retained. Both true receiving values at tau_j vanish, and the stopped feature remains zero. The pair consequently has the exact positive reservoir

    J=delta^2-a_0^2-a_1^2>=0,
    E J(t)+E int_0^(t wedge tau_j)
                      [Gamma_q(a_0)+Gamma_q(a_1)]ds
       <=E J(0)<=C_H alpha delta+o_j(1).              (MBH7)

Initial conditional near-bit errors and all BSH coarse/fine support arguments remain valid. In particular a_0>0 implies W_j<delta, a_1>0 implies W_j>1-delta, and every true box receiving coordinate is zero.

What is lost is explicit and material: MBH6 supplies no positive multiple of the raw A_W or of the absolute paired curvature of a_i. The strict SAC/OHR reserve does not follow from the near-martingale identity alone.

## 3. A bounded martingale close to the raw field on the SAME law

There is also an exact bounded martingale available without asserting that it is a new deterministic phase field or a Markov selection.

Let R_t=W_j(t wedge tau_j,Z_(t wedge tau_j)) and let S=H wedge tau_j. Use the actual filtration, retaining its original bit. Define

    F_t=E[clip(R_H,0,1) | F_t^actual], 0<=t<=H.       (MBH8)

Here R_H=W_j(S,Z_S), and the repeated letter F in the conditioning denotes the filtration only. The process in MBH8 is a bounded [0,1]-valued martingale. After tau_j its terminal quantity is already known, so it is constant. It does not replace I.

The stopped raw equation gives
E[R_H | F_t^actual]=R_t+E[int_(t wedge tau_j)^S g_j(s)ds | F_t^actual],
with |g_j|<=eta_j. The positive stopped barrier in MBH3 is a supermartingale after adding eta_j times the pre-exit clock. Conditional optional sampling therefore yields

    |F_t-R_t|
      <=E[dist(R_H,[0,1]) + eta_j(S-t wedge tau_j)
                                                   | F_t^actual]
      <=B_j(t wedge tau_j,Z_(t wedge tau_j)).         (MBH9)

All quantities are integrable by the fixed-j stopped bounds and the actual row-uniform barrier maximal estimate. Localization can be removed using the nonnegative barrier and that maximal bound.

Consequently this martingale obeys the exact native entropy reserve

    H_F(t)=F_t(1-F_t)>=0,
    E([F]_s-[F]_t | F_t^actual)<=H_F(t), t<=s<=H,
    E [F]_H<=E H_F(0)<=C_H alpha+o_j(1).              (MBH10)

The last bound follows from initial near-bit fidelity and MBH9, since H_F<=|F-I| for either bit. The bracket in MBH10 is the FULL martingale quadratic variation. No martingale representation or absence of an additional continuous martingale part is assumed.

## 4. Exact bounded features from the martingale repair

Write B_t for the stopped barrier and set

    tilde_a_0=(delta-F_t-B_t)_+,
    tilde_a_1=(F_t-1-B_t+delta)_+.                    (MBH11)

These are bounded disjoint submartingales, because F is a martingale, -B is a submartingale, and positive part is increasing and convex. They lie in [0,delta]. At a true box exit B>=2M_j>=2 while F lies in [0,1], so both receiving features vanish exactly.

The pathwise approximation MBH9 preserves the ORIGINAL deterministic-field support implications:

    tilde_a_0>0 => W_j<delta,
    tilde_a_1>0 => W_j>1-delta                         (MBH12)

at each alive phase. Thus the same sharp raw modulus supplies the exact BSH fine support gap, even though F itself need not be a deterministic function of current phase. Initial feature deficits are bounded by |W_j(0)-I|+2B_j(0), hence remain O(alpha). The squared-feature reservoir again has initial mean O(alpha delta) and pays its full bracket.

For this optional construction any continuous martingale bracket and any zero-phase label jump are retained. Convex powers of the features receive favorable terms from such extra label noise; an application may not silently identify it with the original velocity jump measure. A phase/label current must use their actual joint characteristics. The original phase law still has its full even stable row MBH1, and no new physical jump law or color prior has been substituted.

## 5. What this changes

The legal improvement over merely writing down the algebraic comparison coefficient is a SAME actual law with vanishing raw drift, exact bounded inside-shifted features, and zero true receiving features. The optional repair supplies a genuinely bounded martingale and its conditional future bracket reserve. This can simplify a source-sensitive current or a terminal martingale-score calculation.

It does not supply a Gaussian clock for that full current. In particular MBH10 alone is not a conditional estimate for every Gaussian posterior, and no phase-space density or normal/Borel trace follows.

BSH28 v1: notes/root_bounded_shifted_hinges_exact_reservoir.md, blob 7f2970c0ef95bd764a1ccb81b0e7c92ca98228b3.
The exact inherited GEC candidate and audit bytes are listed in Section 1.
Fixed authorized window: 2026-11-17 20:39:15--2026-11-18 04:39:15 UTC.
