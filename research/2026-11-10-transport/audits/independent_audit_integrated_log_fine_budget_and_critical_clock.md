# Independent audit of the integrated logarithmic fine budget

Date: 2026-11-10 UTC. Auditor: /root/old_prior_current.
Audited source: ../notes/integrated_logarithmic_fine_budget_and_critical_clock.md
Exact version 2 blob: c70dd6a3dca90da8b3718f11048982872a779bbe.

Verdict: **NO_GAP_FOUND in the stated auxiliary fine-face bound and
conditional closing criteria.** The remaining signed-current inequalities
LFB11 and LFB22 are assumptions, not established conclusions.

I read the full source and reconstructed the classifier/layer-cake step,
the logarithmic averaging, the direct unregularized Brier reduction and
the horizon-clock qualification. I also checked CGO's exact clock
hypotheses. Version 2 explicitly carries over the necessary A>=0
hypothesis and defines immutable Brier risk rather than leaving the
meaning of binary Bayes risk implicit.

## 1. Same-prior requirement and the classifier

The mixture age h_0 is fixed throughout all copy scales. Thus after the
change c=L-exp(-z), the physical tagged measure is the SAME M_(alpha,c),
not a different population depending on z. The observed birth coordinate
s is retained, so the common classifier can use theta_alpha(s+c,x).
No normalization by a small birth or color mass enters.

Let epsilon_z=alpha z/[16(1+sigma)]. For two points in the opposite
level sets, their theta difference is at least 1-2epsilon_z.
The normalized modulus gives

    |x-y| >= exp[-C_1(1+sigma)]
                    (1-2epsilon_z)^((1+sigma)/alpha)
             >= C exp(-z/4),

using epsilon_z<=1/16 and log(1-2epsilon_z)>=-4epsilon_z.
With tau=exp(-z), the actual displacement beta-moment is O(exp(-beta z)).
The bad-displacement probability is consequently O(exp(-3beta z/4)).
This works for a displacement correlated with X,V,I; Markov's inequality
does not require independence.

Outside that displacement event, a nearer-level-set classifier is correct
whenever the incoming decoder deficit is at most epsilon_z. If one level
set is empty, its entire wrong color is already in the decoder-deficit
event. The squared-loss Brier optimum is bounded by the error of this
binary-valued classifier. This proves the exact form needed in LFB5.

## 2. The integrated fine budget uses the actual deficit, not its Markov bound

For every z in the permitted range the physical interval
[L_0-exp(-z),2L_0-exp(-z)] is contained in [L_0/2,2L_0].
After changing variables, enlarge to this ONE strip before integrating z.
Tonelli is legal for the nonnegative level-set indicators.

At each fixed physical phase,

    int 1_{|theta-I|>b alpha z} dz <= |theta-I|/(b alpha).

The integrated native linear spatial error is C alpha, giving a constant
after this division. The displacement tail is integrable in z. This proves

    int_(z_0)^(c_*/alpha) bar B^I_alpha(exp(-z)) dz <= C.

For the live-field colors, conditional expectation gives

    |u_F-u_I| <= E[|F-I| | observed data],

and u(1-u) is 1-Lipschitz on [0,1]. Therefore the difference of the two
Brier perspectives is bounded by the same-law phase deficit. Its z
integral is at most C alpha times the range length c_*/alpha.
This proves LFB8. It does not assume any posterior derivative or use a
different prior at each scale.

The initial positive coarse face is inherited from the actual product
birth and its initial native phase error, as in BPS/CGD. It is not derived
from the time-integrated estimate LFB2 alone.

## 3. Power-potential endpoint averaging

For the fixed BRP exponent p in (0,1), the fine bound
bar E<=C[(bar B^F)^p+eta^p] follows by the perspective comparison and
Jensen on a finite total-mass L/birth/output measure.

With ell(tau)=log(e tau_*/tau), the divergent clock integrates exactly:

    int_(exp(-z))^L p/(tau ell(tau)) dtau
        =p log[ell(exp(-z))/ell(L)].

The denominator is bounded below by one and above structurally on
the horizon strip. Hence the amplification is at most C z^p.
Nonnegativity of A ensures that its clock above ANY floor is controlled
by the total clock above the common tau_min.

The native error is retained with its full worst amplification
Z_+^p alpha^(p/2). An extra error created at tau has amplification
C ell(tau)^p, exactly the weight required in LFB12. No unweighted error
has been assigned an unjustified smaller factor.

For D=log(Z_+/Z_-), the probability measure dz/(Dz) gives

    (1/D) int_(Z_-)^(Z_+) [z bar B(z)]^p dz/z
        <=[(1/D) int_(Z_-)^(Z_+) bar B(z)dz]^p
        <=C D^(-p).

The regularizer is eta=sqrt(alpha), so its amplified contribution is
at most alpha^(p/2) Z_+^p. With 0<r_0<r_1<1/2 this tends to zero,
and D=(r_1-r_0)log(1/alpha) tends to infinity. LFB15 follows.

This is additional information beyond CGO's pointwise C/z fine bound.
It does not contradict CGO's optimization within its more limited
pointwise-power estimates.

## 4. Exact Brier homogeneous defect and full current

For Psi_B(P_0,P_1)=P u(1-u),

    phi_0=u^2,       phi_1=(1-u)^2,
    D_B=phi_1-phi_0=1-2u.

A direct substitution into the supporting-plane expression gives

    grad Psi_B(Y') dot Y-Psi_B(Y)=P(u-u')^2.

This identity has the SENDER mass P; no unproved receiving/sender
density ratio appears. The derivative in a reference coordinate is zero,
so the reference tangent is absent in this particular potential.

Write G_i=a P_i+Z_i as in BRCI, with Z_i>=0.
For u'=u+Delta u,

    sum_i Z_i[phi_i(u)-phi_i(u')]
       =2(Z_1-u Z_total)Delta u-Z_total(Delta u)^2.

Adding the common term -aP(Delta u)^2 recovers the complete Brier
covariance-minus-square current of the actual law. Thus LFB18's sign
and common-defect allocation are correct. All natural physical tails
and the original copy subtraction remain inside G_i.

## 5. Live field, source and floor-independent error

The live cross is +2 E[Q_row Delta F Delta u] under reversed physical
time, agreeing with LFC. On |w|<=1, Q_row<=C a(w). Conditional Cauchy
and Young spend at most one half of aP(Delta u)^2 and leave a constant
multiple of the actual bracket density. The bracket integrates to C alpha
under the same horizon/copy averaging.

On |w|>1, the bounded difference of D_B and the bounded full natural
tail rate give C sqrt(alpha). There is no positive-floor derivative
loss in this estimate. The drift pairing is bounded by the actual
NMS variation C alpha Phi_sigma(alpha), because |D_B|<=1.
This is at most C sqrt(alpha) for every fixed stable order and small alpha.

Only the small-mark part spends a half defect. The unused large-mark
defect is nonnegative, so retaining one half of the FULL common defect
in LFB20 is legitimate.

For the fixed h_0 mixture, let Y be the live colored vector and Y_nu
the recent vector. The vector Y-h_0Y_nu is nonnegative. Positivity,
homogeneity and concavity give

    grad Psi_B(Y) dot Y_nu <= Psi_B(Y)/h_0.

The actual extended birth vector also lies in the nonnegative color cone
and gives a nonnegative gradient pairing. Thus the reversed source is
bounded above by B^F/h_0. This retains the true receiving live field,
including the exiting receiver and postexit frozen record. No replacement
by the immutable tag is used in this source computation.

These checks establish LFB20--21 with the claimed floor-independent
C sqrt(alpha) averaged native error. The argument is direct at p=1;
it does not take a singular limit of BRP's p<1 concavity constants.

At any fixed positive floor, copy-score bounds and the usual paired/PV
small-mark convention justify the current calculation. The full tail is
retained, and no derivative of the measurable coefficient is invoked.

## 6. The coefficient-one criterion and horizon quantifiers

Under the explicitly conditional LFB22, Gronwall amplifies a fine Brier
risk by C z. Average against dz/(D z); the integrated fine budget supplies
C/D. The native C sqrt(alpha) error is amplified at worst by Z_+,
giving C alpha^(1/2-r_1). The extra error has the required ell(tau)
weight. These are exactly the terms in LFB24.

The common minimum floor exp(-Z_+) is fixed before the classical,
inner-cutoff and true-exit limits. Every subsequently averaged floor is
above it. The proof does not choose a random floor, inspect a trajectory,
or choose a floor after the classical limit.

For the tight-clock version, the ONE horizon set

    {int_(tau_min)^L A <= K}

works for every averaged floor because A>=0. At fixed K the integrated
fine and error estimates can be restricted by nonnegativity, at a cost
C exp(K). The complementary coarse face is bounded by a constant times
its horizon Lebesgue measure, using the uniform mass bound. First take
alpha to zero at fixed K, then let K tend to infinity. No conditioning
of the physical process is introduced.

A signed A with only its total integral controlled would not suffice;
version 2 has explicitly excluded that issue by requiring A>=0 or using
its positive part.

## 7. Exact audit boundary

The following are established within the source's inherited native scope:

1. The fixed-prior integrated logarithmic fine Brier budget LFB8.
2. The direct Brier half-defect/live/source reduction LFB20--21.
3. The conditional endpoint criteria LFB15 and LFB24, including their
   precise error weights, floor order and tight-horizon extension.

The heterogeneous signed-current upper bounds LFB11 and LFB22 remain
UNPROVED. Neither the integrated budget nor its endpoint averaging proves
those current bounds. Frozen diagnostic populations do not supply them.

Exact supporting sources reconstructed or used through their matching
audits:

- LFB v2, c70dd6a3dca90da8b3718f11048982872a779bbe.
- CBF, 938529b7a5bb5f0cd8a5a514b8c591de0e652fa2; joint audit
  9f8af6b52c76020c67495b8534e8c2d90d712140.
- CGD, 339b9379c796492031a1436546be9062e866fc4d; my matching audit
  185752ba1ffbb634798906207515c049f4d294a7.
- BRCI, f2cdcb0798bb547a06b8761f67ddaaaa61b6386a; my matching audit
  55493b9f4c43dde9735a3b2ef4f8070ebe8767f8.
- CGO, c803b5d3eb2d358bc4b5345ff21143fd3bada4ed, read for its
  nonnegative-clock and location-sensitive error hypotheses.
- LFC v2, df1a5eba2e069c9084e513f7fdac5e80701ea37e; matching audit
  0270b5d8be6a8075dc6d4dfbaed2235b016c2cb0.

This audit was performed analytically through the functioning connector
during the local executor outage. No local numerical execution is claimed.
