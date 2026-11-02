# An exact no-gap age-current distribution from oriented rank intervals

Date: 2026-11-02. Author: /root/signed_current.
Status: exact actual observation-limit identity and quantitative
distribution bounds; independent audit requested. The current below
is a canonical DISTRIBUTION. It is not asserted to be an absolutely
summable unweighted crossing measure or a nonlinear entropy estimate.

## RID1. Actual age tag and physically observed rank

Use the bounded-jump actual kinetic law on a buffered finite horizon
[0,T], with continuous nonatomic spatial CDF F_t and continuous rank
R_t=F_t(X_t). Retain a genuine finite-rate annular source category and
a deterministic birth interval I compactly inside (0,T). A bounded
predictable pre-source indicator E_tau may further select births.
Let

           T_k(t)=sum_(tau in I, tau<=t) E_tau k(t-tau),

where k is a nonnegative C1 age kernel with finite k(0). At each fixed
age parameter this tag has finite pathwise variation and finite count
moments. In particular this applies to exponential and logarithmic
age kernels, without imposing a deterministic count cap.

For one independent standard Gaussian N, fixed along the first path,
observe X^e=X+epsilon N and write

 R^e_t=F^e_t(X^e_t),
 a_e(t,r)=E[T_k(t)|R^e_t=r],
 j_e(t,r)=rho_e Cov(T_k,V | R^e_t=r).              (RID1)

The observed rank is absolutely continuous. Its exact derivative is

 (R^e)'_t=rho_e(t,X^e_t)[V_t-u_e(t,X^e_t)].        (RID2)

This follows from the observed spatial continuity equation and X'=V.
The fixed Gaussian scale gives bounded smooth spatial derivatives and
an integrable time derivative, so the ordinary AC chain rule is legal.

For a C1 time/rank test phi, let Phi(t,r)=integral_0^r phi(t,z)dz.
Conditioning RID2 at the observed position gives

 integral j_e phi dt dr
                   =E integral T_k(t)phi(t,R^e_t)dR^e_t. (RID3)

Integrating the actual FV tag by parts makes the right side finite
without any crossing-count estimate. Uniform nonatomicity gives
R^e->R uniformly in probability; fixed-k count moments pay all FV
terms. Hence RID3 has the unique zero-observation limit

 J_k(phi)=E[T_k(T)Phi(T,R_T)-T_k(0)Phi(0,R_0)]
       -E integral Phi(t,R_t)dT_k(t)
       -E integral T_k(t)Phi_t(t,R_t)dt.           (RID4)

The source jumps and both temporal faces are included. This remains
legal when R itself has no established BV property. It defines the
canonical observed signed rank-current distribution.

## RID2. Oriented interval formula with no velocity denominator

For r_0,r_1 in [0,1], let iota_(r_0,r_1) be signed Lebesgue measure on
the oriented interval from r_0 to r_1. Its variation is |r_1-r_0| and

 <iota_(r_0,r_1),phi(t,.)>=Phi(t,r_1)-Phi(t,r_0),
 partial_r iota_(r_0,r_1)=delta_(r_0)-delta_(r_1).  (RID5)

Apply RID4 to one birth and subtract the same product-rule identity
with the frozen rank R_tau. This gives exactly

 J_k(phi)=E sum_(tau in I) E_tau {
   k(T-tau)<iota_(R_tau,R_T),phi(T,.)>
  -integral_tau^T k'(t-tau)<iota_(R_tau,R_t),phi(t,.)>dt
  -integral_tau^T k(t-tau)<iota_(R_tau,R_t),phi_t(t,.)>dt }.
                                                               (RID6)

No individual crossing appears. This identity includes all velocity
gaps and all actual source continuations.

Define the finite signed interval measure

 B_k(dt,dr)=E sum_(tau in I,tau<t)
                  E_tau k(t-tau)iota_(R_tau,R_t)(dr)dt,

 A_k(dt,dr)=E sum_(tau in I,tau<t)
                 E_tau[-k'(t-tau)]iota_(R_tau,R_t)(dr)dt,

 F_(k,T)(dr)=E sum_(tau in I)
                       E_tau k(T-tau)iota_(R_tau,R_T)(dr).

Then RID6 says

             J_k(phi)=A_k(phi)-B_k(phi_t)+F_(k,T)(phi(T,.)). (RID7)

For exponential k_h(a)=h^(-1)e^(-a/h), A_h=B_h/h. One may write
J_h=(partial_t+1/h)B_h plus the displayed terminal face when B_h is
extended by zero outside [0,T]. The weak formula RID7 fixes the
boundary convention and avoids an implicit omitted delta_T term.

## RID3. Actual rank-displacement bounds pay both signed measures

The needed estimate is an endpoint estimate, not an unweighted count.
On a fixed positive-q source cohort satisfying USP10, the same initial
cone argument used for USP11 gives, for every finite integer p,

 E sum_(selected tau) |R_(tau+a)-R_tau|^p<=C_p a^p.  (RID8)

Here is its independent justification. The rank difference is the
independent-partner expectation of the difference of the two order
indicators. Its absolute value is at most the conditional probability
of an order reversal. Such a reversal requires

 |X_tau-X'_tau|<=C a(1+|V'_tau|+2^j)

on the bin where the true future velocity increments are at most 2^j;
the first post-source velocity is bounded in this localization. The
initial partner cone has mass at most C L a 2^j by USP10's weighted
linear-density bound. With p independent partners the initial cones
contribute (C L a 2^j)^p. Conditional bounded-jump increment tails have
arbitrarily high polynomial decay and pay the j sum. Compensate the
true source only after reducing to pre-source variables. This proves
RID8 without counting repeated meetings.

For the whole retained source, use SCP6's weighted partner Frostman
bound with any admissible 0<eta<beta and its incoming-velocity moments.
The same UNIT cone estimate (no weighted-clock factor) gives

 E sum_(tau in I) |R_(tau+a)-R_tau|<=C a^eta.        (RID9)

On the partner velocity shell 1+|v| comparable to 2^l, its ordinary
mass is bounded by 2^(-3l) times SCP6's weighted measure. The cone
radius is C a(A_0+2^l+2^j), A_0=1+|V_(tau-)|. Summing l yields
C a^eta(A_0^eta+2^(j eta)). The uniform conditional future tail pays j,
and ordinary incoming moments pay A_0. In the H6 scope one may choose
eta small enough for the displayed SCP6 moment requirement. No second
position moment or inverse quantile slope is needed for this cone proof.

For sources in I, the fixed terminal separation pays older ages and
the terminal face. Integrating RID9 against k_h and -k_h' gives

 ||B_h||<=C h^eta,
 ||A_h||<=C h^(eta-1),
 ||F_(h,T)||<=C h^(-1)e^(-dist(I,T)/h).             (RID10)

These are total variation norms of the displayed finite signed interval
measures, not of J_h itself. Hence

 |J_h(phi)|<=C h^(eta-1)||phi||infinity
                  +C h^eta||phi_t||infinity+terminal face. (RID11)

On a fixed USP10 cohort, RID8 gives the stronger bounds
||B_h||=O(h), ||A_h||=O(1). For the logarithmic kernel k_[h], the
corresponding whole-source bounds are

 ||B_[h]||=O(1/log(1/h)),
 ||A_[h]||=O(h^(eta-1)/log(1/h)),                  (RID12)

with its explicit O(1/log(1/h)) terminal face. On a fixed linear-density
cohort the A_[h] bound improves to O(1). These follow by integrating
a^eta against k_[h] and its stated derivative bound.

## RID4. Full signed even-mark cancellation on finite-density births

Assume now the whole graph, a constant EVEN annular mark intensity,
and the fixed predictable USP10 selection of SCC. Put

 H_(tau,a)=Phi(tau+a,R_(tau+a))-Phi(tau,R_tau)
                   -integral_tau^(tau+a) Phi_t(s,R_s)ds.

The actual USP source rank response and RID8 give

 H_(tau,a)/a -> phi(tau,R_tau) w/q(tau,R_tau)       (RID13)

in the summed source-Palm L1 sense. Indeed the endpoint quotient has
the stated source-almost-sure limit; RID8 gives uniform integrability.
The smooth time term cancels to first order. This argument concerns
only rank endpoints and finite-dimensional primitives, not a receiving
graph or a signed count at small velocity gaps.

Because the selection is pre-source and does not depend on w, genuine
source compensation and evenness give

           G_phi(a):=E sum E_tau H_(tau,a)=o(a).   (RID14)

Stop each summand at its true terminal horizon when a is larger.
The exact primitive formula RID6 can equivalently be written as the
distributional age integration

 J_k(phi)=k(T)G_phi(T)-integral_0^T k'(a)G_phi(a)da, (RID15)

after this stopped extension in age. This notation does NOT assert
that G_phi has bounded variation. The right side is its definition
by integration against the smooth age kernel, derived from RID6.

The exponential Abel calculation using G_phi(a)=o(a) proves

                         J_h(phi)->0.             (RID16)

The logarithmic Cesaro calculation proves the same for J_[h]. Both
statements include ALL velocity gaps. They concern the canonical
distributional observation limit of RID4; they do not assert absolute
integrability of the actual pair quotient (T-T')/(V-V').

## RID5. The interval field is a cumulative label defect

For the whole constant source with no pre-state selection, B_h has a
rank density b_h(t,r). Write a_h(t,r)=E[T_h(t)|R_t=r] and let

 bar a_h(t)=lambda integral_(I cap [0,t]) k_h(t-s)ds.

The pre-source rank is uniform under genuine constant compensation.
Differentiating the oriented interval in r therefore gives exactly

 partial_r b_h=bar a_h-a_h,
 b_h(t,0)=b_h(t,1)=0,
 b_h(t,r)=bar a_h(t)r-integral_0^r a_h(t,z)dz.      (RID17)

Thus the interval field is not a new independent prior. It is the
actual cumulative source-label defect, with TV in r at most 2 bar a_h.
RID10 also makes it small in L1(time,rank). Smallness of this primitive
does not bound the entropy of its derivative a_h: arbitrarily fine
concentration would be compatible with those two bounds alone.

For the actual source current, RID7 is precisely the distributional
form of the exact cumulative label balance. It adds useful quantitative
negative-Sobolev information and, on finite-density cohorts, the signed
even-mark cancellation, but no nonlinear renormalization theorem.

## RID6. Remaining closing obligation

The target entropy current tests j_(h,e) against the observation-
dependent derivative partial_r log(1+a_(h,e)). RID4 and RID16 only
pass fixed smooth tests. RID11 controls a time derivative of such a
test as well as its size; it does not pay the actual receiving derivative.
One cannot insert that rough test in RID15 or in GCD's source-age
transfer without a separate integrability/chain-rule argument.

The all-gap signed distribution and the fixed-gap actual pressure
measure are therefore distinct completed objects. The unresolved task
is to link them with the nonlinear receiving entropy, or obtain a
normal-current estimate which legitimizes that pairing. No ordinary
rank BV or absolutely summable crossing count is claimed here.

Sources: ASP/HLS for actual FV labels and count moments; USP10--12
and SCC for the true annular response; SCP6/WSC for the initial cone
and conditional future-tail estimates; PPA/CPP for physical Gaussian
observation and rank convergence. No phase-Markov premise is used in
RID1--4; the statements apply also to the EAF replacement law.
