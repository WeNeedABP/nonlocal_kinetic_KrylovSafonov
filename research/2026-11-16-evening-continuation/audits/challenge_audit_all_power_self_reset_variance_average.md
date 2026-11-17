# Audit of the all-power self-reset and variance-average estimate

Date: 2026-11-17 UTC. Reviewer: /root/challenge_geometry.
Candidate: ../notes/root_all_power_transport_self_reset_variance_average.md
Version: VAP26 v1, Git blob **cebcbc29fe714304b84580cf97cc65ab50ee5944**.
Verdict: **NO_GAP_FOUND in VAP1--4 and the stated fixed-power scope**.

The reviewer read the complete frozen candidate, reread the complete
load-bearing VSA calculations, and independently reconstructed the
power extension, including its base reweighting and boundary terms.
The reviewer authored VSA26, so this is not an independent re-audit
of that inherited quadratic lemma. It is a separate audit of VAP's
new all-power reduction and its stated limitations. No unrestricted
communication or entropy-source theorem is certified.

## 1. Exact law and source requirements

The population is the ordinary actual law of an immutable birth bit I.
Its marked constant-rate reset has the literal source
mu_(I,X) tensor eta. The remainder of the physical velocity generator
is retained. The raw-X Student observation is independent of the
raw-V Gaussian observation, and the variance b is revealed. The
noise scales are fixed while physical currents are computed.

These restrictions are used, rather than cosmetic: the incoming
posterior is u_X for this self-source. It is generally different for
the old-parent source of a recent seeded population. The candidate
does not make that substitution.

The moment required for transport is inherited explicitly from VSA.
The finite reweighting below multiplies the law by I+s, so for each
fixed s it preserves that moment. Its constants need not be uniform
in s because the eventual positive representation integrates the
actual information and Fisher quantities exactly.

## 2. Directed source identity

For phi(x)=x^gamma, the derivative of the perspective m phi(n/m)
in the direction (delta m,delta n) is

    [phi(u)-u phi'(u)] delta m + phi'(u) delta n.

The source output has total density m_B and colored density m_B u_X.
Consequently its forward power current is

    a_* int m_B [phi(u_b)+phi'(u_b)(u_X-u_b)]
        -a_* int m_b phi(u_b).

Adding and subtracting int m_B phi(u_X)=int m_X phi(u_X) gives
exactly -a_*[Q_(gamma,b)+J_(gamma,b)]. Since the full bit moment
is unchanged, this is also the reverse information-gap current.
This verifies both the orientation D_gamma(incoming,current) and
the absence of an extra normalization term.

The Gaussian score covariance identity is unchanged for the power
perspective. It gives gamma(gamma-1)b times the displayed mixed
gradient integral in VAP1, with the stated reverse-time sign.

## 3. Same-law positive representation

Put mu_s=(I+s)mu and F_s=I/(I+s). The two values of F_s are 0 and
c_s=1/(1+s). The observed base and posterior are

    m_s=m(u+s),       u_s=u/(u+s).

The FULL quadratic moment is

    int F_s^2 dmu_s = E I/(1+s) = E h_s(I),

where h_s(x)=x^2/(x+s). The observed square is int m h_s(u).
Thus the quadratic variance of this scaled bit is exactly the
h_s information gap; it is not a square gap with a silently changed
constant full moment.

Because I is immutable and birth measurable, multiplying the whole
law by I+s preserves its original common row. Moreover

    (I+s) [mu_(I,X) tensor eta] = Pi[(I+s)mu].

Every s therefore retains its actual SELF-source. No conditioning
on a future reward or different coefficient posterior is inserted.

For the Student score estimate, write F_s=c_s I and u_s=c_s v_s
under this reweighted base. The gradient square and the conditional
variance both gain c_s^2. Applying the binary Student log-odds
estimate to v_s gives precisely the candidate's p^2/epsilon^2
constant. Base mass homogeneity is immediate from the integrals.

The directed refit identity checks by direct differentiation:

    h_s''(x)=2s^2/(x+s)^3,
    D_(h_s)(a,c)=s^2(a-c)^2/[(a+s)(c+s)^2].

The incoming reweighted density is m_B(a+s), and its predictor
difference is a/(a+s)-c/(c+s). Its squared loss is therefore exactly
D_(h_s)(a,c), with the correct incoming argument first.

For 1<gamma<2, substituting s=x t into the positive integral gives

    [sin(pi(gamma-1))/pi] int_0^infinity
                x^2/(x+s) s^(gamma-2) ds = x^gamma.

The h_s gap, both Q terms and the directed source refit all integrate
to their power versions. Their integrands are nonnegative, so Tonelli
applies without a signed cancellation. For fixed gamma>1 the power
refit is bounded on [0,1]^2 and the source has finite mass.

The mixed transport is controlled absolutely by the same positive
Young terms before the s integral. Thus the proof does not interchange
an otherwise unjustified signed integral. Integrating VSA13--15 proves
VAP2 with exactly 2p^2 B_0/(a_* epsilon^2), independent of gamma.
The endpoint gamma=2 is the original quadratic estimate.

## 4. Heat factor and variance boundaries

For covariance b Id, the observation heat operator is one half of
the velocity Laplacian. The relative-power identity is therefore

    partial_b G_gamma = [gamma(gamma-1)/2]
                     int m u^(gamma-2)|grad_z u|^2.

At gamma=2 this reduces to VSA's factor-one Fisher identity. This
also follows from the positive reweighted quadratic representation;
the coefficient is not missing a factor two.

Writing Q_b=G_X-G_b gives partial_b G_b=-partial_b Q_b. On a
positive variance interval, integration by parts gives

    int b partial_b G_b db = -[b Q_b] + int Q_b db.

The lower boundary tends to zero since Q_b is bounded, regardless
of whether the latent velocity law has a density. This is exactly
VAP4, including the upper endpoint -Q_(gamma,B_0). The zero-variance
Bayes-risk limit can also be obtained by bounded continuous decoder
approximation as in VSA; no zero-variance Fisher value is required.

The moving upper variance derivative is

    partial_(B_0) overline(G_gamma)
        =[overline(Q_gamma)-Q_(gamma,B_0)]/B_0.

It has the sign and endpoint stated in Section 4. Moving the spatial
Student width requires its separate score term; it is not part of
the fixed-scale inequality. The same positive representation passes
the quadratic C/epsilon information-gap bound to each power.

## 5. Entropy qualification and faces

For a binary label, (u-u^gamma)/(gamma-1) tends to -u log u and is
integrably bounded on [0,1]. Hence the normalized information gap
has the claimed one-sided entropy limit. Adding the complementary
bit gives the ordinary conditional binary Shannon entropy.

The incoming normalized directed refit tends to

    u_X log(u_X/u_b)-u_X+u_b,

with its usual extended-value conventions. A quadratic loss bound
does not provide finite expectation of this logarithm, particularly
uniformly over b down to zero. The candidate explicitly does not
claim a finite Shannon source ledger or cancel this possible infinity
against a velocity current. That qualification is necessary and is
correctly retained. Normalizing removes the apparent gamma-1 gain
from the transport clock; no arbitrarily small clock follows.

At a product birth the extra noisy velocity is independent of the
bit conditional on the noisy position, so Q=J=0. At later times
conditional Jensen gives 0<=G_(gamma,b)<=G_(gamma,X). These are
valid face-preservation statements, not a proof of a positive
position-only coarse face as epsilon tends to zero.

No correction is requested. The residual physical collision current,
moving observation costs, and the native coarse-to-fine argument
remain outside the result exactly as stated.
