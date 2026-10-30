# A localized entropy budget for a positive future-birth supermartingale

Date: 2026-10-30. Author: `/root`.
Status: complete auxiliary derivation; independent audit requested.
This proves an entropy-bracket bound and its endpoint-posterior bridge
consequence. Applying it to a clock-conditioned terminal rectangle still
requires the stated filtration and source checks.

## FEB1. A general finite-horizon lemma

On an interval [a,b], suppose R is a nonnegative cadlag process with

    R_s=R_a+(M_s-M_a)-(D_s-D_a),
    0<=R_s<=K,  R_b=0,

where M is a true square-integrable martingale and D is continuous,
predictable, increasing, and integrable. Here K is deterministic and
finite. Then m=E R_a=E(D_b-D_a), with 0<=m<=K. The convex entropy
bracket for Phi(r)=r log r, Phi(0)=0, is

    A_Phi=(1/2) integral_a^b 1/R_(s-) d<M^c>_s
       +sum_(a<s<=b) [Phi(R_s)-Phi(R_(s-))
                              -Phi'(R_(s-))Delta R_s].

It is understood by increasing positive regularization at zero. In
particular an infinite jump term from zero to a positive value is
admitted provisionally. The lemma proves that its expectation is finite:

    E A_Phi <= m[1+log(K/m)] <= K.                       (FEB1)

The expression is zero when m=0. This is a localized budget: it uses
the amplitude K on this one interval, rather than a global upper bound
for an unrelated terminal weight.

## FEB2. Proof, including zero values and jump terms

For epsilon>0 use

    Phi_epsilon(r)=(r+epsilon)log(r+epsilon)
                                      -epsilon log epsilon.

On [0,K] this is smooth, Phi_epsilon(0)=0,
Phi_epsilon'=1+log(r+epsilon), and Phi_epsilon''=1/(r+epsilon).
The jump Ito formula and the martingale property give

    E A_epsilon
      =-E Phi_epsilon(R_a)
              +E integral_a^b Phi_epsilon'(R_(s-))dD_s
      <=-Phi_epsilon(m)+(1+log(K+epsilon))m.             (FEB2)

The last line uses Jensen at the initial value and the pointwise upper
derivative bound. All martingale integrands are bounded for fixed
epsilon, so expectation of the martingale term is zero. Localization
followed by the L2/integrability hypotheses gives the same calculation
if a proof is first written for bounded stopping intervals.

The continuous bracket integrand increases as epsilon decreases. For
any two nonnegative values x,y, the jump Bregman term is

    (y-x)^2 integral_0^1 (1-theta)
                         /[x+theta(y-x)+epsilon] dtheta,

and therefore also increases. Monotone convergence in FEB2 proves the
first inequality in FEB1. The function m[1+log(K/m)] is increasing
on (0,K] and equals K at K. This proves the second inequality. The
finite result in particular excludes a positive jump from a zero R
on a set of positive expected entropy mass; no logarithm at zero was
silently discarded. Continuity of D is essential for the displayed
jump identity Delta R=Delta M.

## FEB3. Entropy of an endpoint-posterior bridge is paid by the jump bracket

Consider any actual physical jump j in the interval. Retain permitted
incoming data H_j which include the value c=R_(j-), and an endpoint
W_j with its actual bounded even Gaussian-tilt law p_j. Suppose the
chosen weighted auxiliary bridge is the endpoint posterior of the
physical post-jump value R_j. Write

    b_j(w)=E[R_j|H_j,W_j=w],
    m_j=E[R_j|H_j].

EWB, by homogeneity, gives its nonnormalized current energy

    E_j=2 [integral p_j b_j log b_j-m_j log m_j].         (FEB3)

Conditional Jensen first over any additional post-jump information
implies

    E_j/2 <= E[Phi(R_j)|H_j]-Phi(m_j)
            <= E[Phi(R_j)-Phi(c)-Phi'(c)(R_j-c)|H_j].    (FEB4)

The second inequality subtracts the nonnegative Bregman term from c
to m_j. Positive regularization proves it also when c=0; FEB1 pays
the resulting limit. The conditional mean m_j need not equal c for
this inequality. Thus no independence of the extra conditioning and
the actual jump has been smuggled into the comparison.

Sum first over finitely many retained actual jumps, then increase the
collection. All terms are nonnegative. FEB1 and FEB4 yield

    E sum_j E_j <=2 E A_Phi <=2K.                        (FEB5)

The actual endpoint null-set/disintegration requirements are the same
as in SDR/UMR/EWB. Conditioning that changes the endpoint law to a
different, unsupported bridge law is not allowed. Gaussian observation
and mixing preserve the current-energy inequality by the convex
matrix perspective. Uniform ellipticity converts matrix-inverse
energy to ordinary velocity-current energy with structural constants.

This is an energy statement for the specified post-jump-posterior
bridges. If m_j differs from c, a global weighted state equation must
also retain the resulting left-edge weight change. FEB5 alone does
not assert that these bridge pieces form a source-free Doob family.

## FEB4. The ordinary physical future-birth remainder

TSC4, `clock_terminal_rectangle_source_conversion.md`, gives, for a
fixed physical terminal time t and s in [t-epsilon,t],

    R_s^t=E[(1/h) integral_s^t e^{-(t-r)/h}a_r dr |F_s],
    dR_s^t=dM_s^(R,t)-(1/h)e^{-(t-s)/h}a_s ds,
    0<=a_s<=a_max,  R_t^t=0.

This uses the ordinary physical filtration. In particular

    0<=R_s^t<=a_max(1-e^{-(t-s)/h})<=a_max epsilon/h.

The bounded process and its finite drift supply the required L2
martingale on a finite interval. FEB1 therefore proves

    E A_Phi(R^t;[t-epsilon,t])<=a_max epsilon/h.          (FEB6)

This is stronger, for entropy-current purposes, than merely dividing
TSC's L2 bracket O(epsilon^2/h^2) by an uncontrolled small density.
For actual permitted endpoint-posterior bridges of this remainder,
FEB5 costs O(epsilon/h), uniformly in the strip width. Its strip
average has the desired O(1/h) scale. A Young inequality still needs
an actual positive Fisher budget in the same equation.

## FEB5. What is not inferred

The conditional future-birth remainder after revealing the COMPLETE
future clock is generally different from R^t above and has a random
future-count cap. FEB6 cannot be transported to that new process
using the deterministic cap without proof. A possible repair under
investigation conditions only on the disjoint non-A clock and retains
the finite A birth events as genuine physical jumps. This must verify
the enlarged-filtration compensator, the weighted finite-jump terms,
and any left-edge sources before using FEB6 in a covariance rectangle.

Neither FEB1 nor FEB5 bounds ICE's centered-increment history current,
changes the positive anti-heat Fisher sign, or removes the terminal
spatial entropy edge. This lemma supplies a concrete local entropy
budget, not the missing complete DLG current estimate.
