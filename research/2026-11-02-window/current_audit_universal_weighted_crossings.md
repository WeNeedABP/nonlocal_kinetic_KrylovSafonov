# Independent audit of universal weighted crossings and quantile pressure

Date: 2026-11-02. Auditor: /root/signed_current.
Candidate read in full: `rank_universal_weighted_crossing_pressure.md`,
frozen Git blob `9ae66c0d4e80afb66eec90ac15fd13d20b12720e`.
Supporting BPT1--7 and FDC1--7 were read, together with the relevant
MAP Hessian, partial-Legendre, and H^p moment extension sections.

Verdict: **NO_GAP_FOUND, with the intended pure-jump scope made explicit.**
The candidate uses the inherited nonatomicity input on its buffered strip.
It proves weighted crossing/pressure identification, not an unweighted
crossing count, BV rank chain rule, or closure of the research target.

## 1. The scope clarification needed in WCP1

BPT assumes no continuous velocity martingale part and zero symmetric-
truncation drift. The words 'increment-even stable jump row' together
with an H^p martingale bound do not by themselves exclude an additional
Brownian part. Such a part would add an unpaid second-velocity derivative
of the BPT profile. The author was asked to retain the actual pure-jump
and zero-truncation-drift hypotheses explicitly in WCP1. All calculations
below are in that intended scope.

The author incorporated this clarification in candidate blob
`5bcb52cbbf46275b1e57798ebeffcb5b6f1038ca`; the mathematical proof
audited below is unchanged.

## 2. Uniform integrability of the critical quadratic tube

For D'=W, the process G_e(D) is continuous, adapted, bounded, and of
finite variation on each compact sample path. Thus it is predictable,
its quadratic covariation with W vanishes, and the product formula is

    d[W G_e(D)]=G_e(D)dW+g_e(D)W^2 dt.

The dt integral is unchanged by choosing W or W_- there. A bounded
predictable transform of an H^p martingale, p>1, has an H^p bound by
the two BDG inequalities. The endpoint terms are bounded by |W_s|+|W_T|.
This proves the uniform L^p bound for the nonnegative A_e, with no
second moment assumption on a full stable tail. Holder's inequality
then proves the uniform global-speed tail removal WCP8.

## 3. The Gaussian extension of BPT is legitimate

BPT9 is a distributional D inequality for every fixed admissible row.
Convolving its entire profile against a Gaussian in D is valid because
the profile grows only like 1+|Y|^q+|D|^(q/(1+sigma)). The Gaussian has
uniformly bounded q/(1+sigma) moment at widths e<=1. Its derivatives
against that growth are integrable; for fixed positive a the Y generator
also admits the necessary small-mark Taylor and large-mark q-growth
bounds. Thus one may hold the ACTUAL current row fixed and integrate
the D shifts. No translated or frozen future row is substituted.

The positive Dirac term becomes 2g_e(D), and the local-floor error is
still the same finite horizon constant. Endpoint growth is paid by
E|X_s| and the H^p velocity bound, since q<1<p and q/(1+sigma)<1.
The localization/uniform-integrability argument in BPT12 therefore
passes to this Gaussian convolution. Monotone removal of a yields
WCP9 at p_0=1+q<2. Multiplication by
|W|^(2-p_0) 1_(|W|<=epsilon)<=epsilon^(2-p_0) proves WCP10.

## 4. Transverse crossings and the actual absence of meeting jumps

For each finite physical mark annulus, 1_(D_t=0) is predictable because
D is continuous. Its compensated jump count is bounded by the annular
rate times integral P(D_t=0)dt. Independent copies and nonatomic spatial
laws make this zero. Exhausting annuli for each particle proves that W
has no jump at any spatial meeting, almost surely.

For fixed epsilon, transverse meetings with |W|>=epsilon are finite
on a compact interior time interval. Otherwise an accumulation point
would be another meeting; the left or right cadlag limit would have
nonzero speed, and absence of a jump at that meeting would make D
strictly monotone in a neighborhood, a contradiction.

The same argument shows that outside small neighborhoods of those
meetings, |D| stays bounded away from zero wherever the cutoff is
nonzero. Gaussian tails therefore vanish there. Near a transverse
meeting, D is a strictly monotone absolutely continuous coordinate
with derivative bounded away from zero. Changing variables from time
to D and using continuity of W at the meeting gives precisely
|W_tau| chi_epsilon(W_tau) phi(tau,X_tau), with no half weight because
the test is supported in the interior and the Gaussian is two-sided.

WCP7 supplies uniform integrability for this pathwise limit. Choosing
the cutoffs monotonically as epsilon decreases, WCP10 removes all
low-speed tube mass and monotone exhaustion removes the cutoff from
the nonnegative sums. Thus no tangent or accumulation remainder is
left. This does not require finiteness of the unweighted total count.

## 5. Identification of the actual curvature measure

For Gaussian spatial mollifiers, the product kernel in MAP5 is its
Gaussian autocorrelation k_e times a Gaussian centered at the midpoint
of X and X'. A Lipschitz spatial test therefore differs from its value
at X by at most C_phi(e+|D|)k_e(D). The Gaussian estimate
|D|k_e(D)<=C e k_(c e)(D), followed by the uniform L^p tube bound,
makes the expected integrated error O(e).

The weighted crossing limit identifies the main term with C(phi)/2.
MAP's Alexandrov convergence identifies the same term with MA[U].
In the weaker H^p scope, the extra interior time smoothing in MAP8 is
essential: for fixed spatial width, mu_e and J_e are continuous locally
bounded functions, while P_e is only locally L1 in general. The positive
bounded-hinge product argument also works with Gaussian second derivative
and bounded Gaussian-CDF first derivative, so P_e's Gaussian tails do
not require an unproved global velocity second moment.

After time smoothing, the smooth determinant and Legendre formulas
hold. Removing that smoothing is legitimate in L1_loc for the determinant
because mu_e,J_e converge locally uniformly and P_e converges in L1_loc.
This justifies the use of the same canonical curvature measure.

## 6. Positive partial-Legendre pushforward

The smooth calculation gives

    -H_(e),tt=P_e-J_e^2/mu_e at x=Q_e(t,m).

Changing dm=mu_e dx therefore gives exactly the pushforward of
mu_e P_e-J_e^2, with no additional density factor. The preceding time
regularization pays this identity in WCP1's H^p scope.

The bound |U_e-U|<=C e is uniform because the hinge is 1-Lipschitz.
The same bound passes to the partial conjugates. Their concavity in
time makes Pi_e=-H_(e),tt positive, so local uniform convergence gives
weak convergence as positive measures. Nonatomicity and weak continuous
time dependence give joint continuity of F, hence locally uniform
convergence of F_e. A compact mass strip has uniformly bounded spatial
preimage by the uniform first moment of X and of its Gaussian observation.
Thus no spatial tail is lost when the varying pushforward is tested.

These facts establish Pi=(t,F_t(x))_#MA[U] and the stated weighted
meeting representation. At a meeting the two ranks agree exactly.
FDC's actual finite-density trace argument and its inverse-quantile
lemma then give critical-set support {q=0} under the whole graph, with
the precise derivative representative retained.

The positive interval measure M has total velocity mass Pi, but its
distributional velocity derivative can fail to be a finite signed
measure when the unweighted crossing count is infinite. The candidate
correctly does not import PRC's stronger BV/current conclusions.
