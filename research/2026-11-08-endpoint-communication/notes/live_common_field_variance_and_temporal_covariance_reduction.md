# The live common field pays its temporal errors and jump cross term

Date: 2026-11-09. Author: `/root/cohort_decoder`. Abbreviation: LCV.
Status: auxiliary temporal reduction; independent audit requested.
The remaining covariance current is not bounded here.

RIC inserts the raw field in a static copied current. This note instead
uses the ACTUAL live clipped field and its conditional variance. Its
field source and jump cross term are paid by the same TSC history.
The positive source-clock estimate uses the incoming/outgoing squared
errors, so it does not require the source to be a common Markov channel
for the field value.

## 1. The same TSC law and a conditional clipped-field budget

Keep the actual all-horizon TSC law and notation of LHP. Let

    F_t=clip_[0,1]U_alpha(t,Z_t),
    Y_t=I+(1-2I)U_alpha(t,Z_t)=Y_0+N_t-A_t,
    D_t=clip_[0,1]Y_t=I+(1-2I)F_t.

Write the genuine clipped semimartingale as

    F=F_0+M^F+B^F.

The predictable finite-variation B^F is continuous: A is continuous,
the convexity compensators of the actual totally inaccessible jumps
have continuous compensators, and any continuous local-time term is
continuous. A possible continuous martingale part of F is retained.
It is not excluded merely because the physical velocity has no
continuous martingale part.

Let Xi_T be LHP's conditional range envelope, enlarged once if needed,
and define H_s=Y_s+2Xi_T(Z_s)>=0. Conditional Tanaka gives

    E_s(C_T^--C_s^-)<=Xi_T(Z_s),
    E_s(C_T^+-C_s^+)<=Y_s+2Xi_T(Z_s),
    E_s(A_T-A_s)<=Y_s+Xi_T(Z_s).

Here C^- and C^+ are the nonnegative convexity compensators of Y^-
and (Y-1)^+. These are the conditional versions of AHB4; their
initial convex terms and the increasing A terms have the displayed
favorable signs. Since TV(B^F) is bounded by A+C^-+C^+,

    E_s TV(B^F;[s,T])<=C H_s.                        (LCV1)

Squaring the bounded [0,1] process D and retaining its true martingale
bracket then gives

    E_s([M^F]_T-[M^F]_s)<=C H_s.                     (LCV2)

Indeed the terminal D^2 is bounded by D, the initial D^2 is
nonnegative, and the finite-variation product costs at most twice
LCV1. This is the FULL bracket, including any continuous part.

At a true source, H_s uses its POSTstate. LHP's even receiving
pairing, conditional range bound, and only then compensation prove
the same count estimate as LHP7 for the future quantities in
LCV1--2. Therefore the exact CAP weight obeys

    E int_0^T W_(t,tau) |dB_t^F|
       +E int_0^T W_(t-,tau) d[M^F]_t
      <=C[1+(T+C_Gamma)||f||_infinity]D_alpha(T).     (LCV3)

The bracket uses the PREDICTABLE source weight. Its positive Fubini
sum contains [M^F]_T-[M^F]_s and excludes the birth jump, exactly as
required by the physical generator term. If a POSTweight were used,
its additional birth jump square would have to be written separately.
The B^F term has no such ambiguity because it is continuous.

As in LHP, the bound also holds with an arbitrary deterministic
tau(t) after bounding the age coefficient by ||f||_infinity. For
f_L and T=3L, it is O(epsilon_alpha), where
epsilon_alpha=D_alpha(3L), uniformly in L. The law remains Q.

## 2. Live-field conditional variance and its exact temporal terms

At fixed t,tau, let rho be the CAP actual phase population, p its
joint copied density, and

    m(o)=E_rho[F_t|O=o],
    r_F(t,tau)=E_rho F_t^2-int p(o)m(o)^2 do.

Thus r_F=E_rho Var(F_t|O)>=0. The live field, its phase prior and
the copy are the same ones as in LHP; no immutable-tag interpretation
of F_t is imposed.

Let k be the actual weighted original stable multiplier and
0<A<lambda_* its fixed reference copy amplitude. Define

    a(o,w)=E_rho[k(w)|o]-A,
    c_F(o,w)=Cov_rho(F_t,k(w)|O=o),
    J_F=int p int a(o,w)[m(o+(0,w))-m(o)]^2 nu(dw)do,
    C_F=2int p int c_F(o,w)[m(o+(0,w))-m(o)]nu(dw)do.
                                                               (LCV4)

Evenness pairs C_F into c_F delta_w^2 m. The frozen-label part of
the joint-copy information current is exactly C_F-J_F. This is
the general bounded-label version of CBR's algebra.

Let mbar(z)=E_G m(z+G_tau), and let

    X_F=E_rho int k(w)[F(t,Z+(0,w))-F(t,Z)]
                           [mbar(Z+(0,w))-mbar(Z)]nu(dw),
    E_F^jump=E_rho int k(w)[F(t,Z+(0,w))-F(t,Z)]^2nu(dw).
                                                               (LCV5)

The product formula for the TRUE live field adds twice X_F to
the copied information derivative. The second-moment derivative
adds the physical full bracket. Consequently, in the direction
t=t0-tau, the exact risk balance has the terms

    d_tau r_F
       =C_F-J_F+2X_F-E_F^jump-E_F^cont
          -2 E_rho[(F-mbar)dB^F] + S_F^source.       (LCV6)

The B^F term is a time measure when necessary; its total variation
is at most 2E_rho|dB^F|. E_F^cont is the nonnegative continuous
martingale bracket contribution. It has not been set to zero.
At a positive copy floor all jump cross terms are finite by the
actual jump energy and the copied score bound. The formula may be
proved with compact phase tests first and then their justified
positive-copy limits, as in SFC.

LCV6 follows directly from the two identities

    D E_rho F^2=2E_rho[F dB^F]+E_rho d[M^F]
                         +(the actual population source),
    D int p m^2=C_F-J_F+2E_rho[mbar dB^F]+2X_F
                         +(the copied perspective source).

The explicit phase source in the next section is the difference
of those two actual source terms. All other terms in LCV6 keep
their displayed signs.

## 3. A genuine source is bounded by its incoming squared error

Suppose the directed population source is f(tau)(g-m_in), with
the true outgoing phase/field law g and incoming subpopulation
0<=m_in<=p_old. CAP has m_in=p_old and g its true receiver law.
The source field value at a receiver is F_post, and its incoming
value is F_pre. They need not be equal. The contribution in the
BACKWARD copy direction in LCV6 is exactly

    S_F^source=f(tau){
       E_(m_in)[(F_pre-m(O))^2]
                    -E_g[(F_post-m(O))^2]}.          (LCV7)

This follows from the second-moment and perspective product rules;
it does not assume preservation of the source's field-value mean
or second moment. The outgoing square is nonnegative. Since the
CAP phase floor is rho>=theta p_old, with the SAME common field
F_pre on the incoming population,

    S_F^source <= f(tau)r_F/theta.                  (LCV8)

This version uses no Markov-convolution information comparison.
It is compatible with a tag-dependent physical source selection,
provided its true normalized incoming subpopulation is dominated
as stated. The appropriate incoming/outgoing clock must still be
retained. It does not remove the source from the exact balance.

## 4. Absorb the physical jump cross term, retaining half the square

Conditional Jensen and the actual coefficient bounds give

    E_rho E_G int k(w)[m(O+(0,w))-m(O)]^2 nu(dw)
       <=[Lambda_*/(lambda_*-A)]J_F.

Cauchy--Schwarz and Young therefore prove

    2|X_F| <= J_F/2+C E_F^jump,                     (LCV9)

with a fixed structural constant. Combining LCV6--9, dropping
only the favorable negative continuous bracket, yields

    d_tau r_F
       <= C_F-J_F/2+C E_F^jump
                         +2E_rho|dB^F|+f(tau)r_F/theta.
                                                               (LCV10)

This is the desired temporal gain: the explicit live-field cross
term and field source cost the actual small clipped budget, with
no factor tau^(-1). The covariance C_F itself remains.

On a fixed positive-copy diagonal r_F is continuous and of bounded
variation; the product and source estimates above give that claim
before any fine-copy limit. Apply the continuous BV chain rule to
log(r_F+eta), eta>0. LCV3 and LCV10 can therefore be integrated
without differentiating an unpaid raw posterior trace.

## 5. Actual late faces force the remaining common-field covariance

Use LHP's rescaled late diagonals t'+tau'=t0' in [2,3], with coarse
tau'=1. Fix 0<theta_0<1 and eta=epsilon_alpha^(theta_0).
The common field is close to I in the SAME CAP population. Since
F,I are in [0,1],

    |r_F-r_I|<=4E_rho|F-I|.                         (LCV11)

LHP's actual coarse copy overlap and LHP10 thus give r_F>=c_*/2
on the earlier physical strip [1,2] when alpha is small.

At zero copy the conditional variance of the COMMON field given
its physical phase is exactly zero. For each fixed alpha,L choose
a positive fine tau0 sufficiently small that its integrated fine
face r_F is at most eta^2. One justification uses the continuous
bounded estimator F(t,O) in the Bayes variance characterization,
then dominated convergence against the actual finite count weight.
The deterministic CAP weights also converge in total variation.
As in LHP, this retains the later physical strip [2-tau0,3-tau0]
and is not a quantitative claim about a posterior modulus.

Integrating LCV10 divided by r_F+eta, and using LCV3, LCV8 and
Jensen at the fine face, gives

    int_2^3 int_(tau0)^1
       [C_F-J_F/2]/[r_F+eta]d tau dt0
       >=theta_0 log(1/epsilon_alpha)-C
                               -C epsilon_alpha/eta. (LCV12)

The same lower bound holds with the positive part of C_F-J_F/2.
Every explicit clipped-field variation and bracket term is now
O(epsilon_alpha^(1-theta_0)), and the positive source clock is
bounded by (1-theta)/theta. The coefficient covariance must carry
the diverging pressure in this common LIVE field formulation.

Equivalently, a sufficient next estimate is an upper bound of
order C_0+C_1 log L for the positive part in LCV12, uniform in
the positive fine-copy floor. L=alpha^(-p), with p sufficiently
small relative to C_1 and theta_0, would then contradict LCV12.
This is not supplied by LCV9. In particular covariance between
F(t,X,V) and the actual row under a mixed spatial observation
need not be small merely because physical velocity increments
of F are small. RIC's common-state static diagnostic makes that
distinction explicit. A signed temporal or source-receiver argument
for this final covariance is still required.

## Exact source ledger

- AHB, `../../2026-10-30-window/current_ancient_horizon_curvature_budget.md`,
  `1f03dfed40ed048469ae409ca9921d6bc36be82c`.
- LHP, `long_history_aligned_cohort_budget_and_log_pressure.md`,
  `dccb2993af8d7b11044a9082357c4e4ec7ac2c76`.
- CAP, `copy_aligned_positive_age_kernel_clock_and_transfer.md`,
  `8d7628339d889c1fb8b759d78be4474338b9de7e`.
- CBR, `../../2026-10-29-window/binary_curvature_budget_and_fresh_receiver.md`,
  `5dd3b3572b229db29b7b87e036d95964a0d24507`.
- SFC, `../../legacy-root/notes/2026-10-27a/standard_unrevealed_future_copy_balance_20261027a.md`,
  `e408d5a447d86aa2e26fb8b807dcd2c12fbe1967`.
- RIC, `raw_field_insertion_and_receiver_posterior_commutator.md`,
  `f9e9157554d5f8b78ac50cce236b7fba2271027d`.

The incoming-error source observation in Section 3 was supplied
independently by `/root` and `/root/scalar_endpoint` for immutable
tags; the live-field second-moment calculation above gives its
stated field-value form.
