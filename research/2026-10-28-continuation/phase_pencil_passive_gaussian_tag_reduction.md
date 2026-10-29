# Passive Gaussian channels reduce an exact spatial tag to active position

Date: 2026-10-28. Author: `/root/lph_audit`.
Status: complete auxiliary candidate; independent audit requested.
This is an actual limiting-law reduction. It does not resolve the
remaining lower-dimensional exact-tag obstruction or the target.

## PGT1. Precise hypotheses and conclusion

Split physical coordinates into active dimension m>=1 and passive
dimension p>=1, with d=m+p. Write X=(X_A,X_P), V=(V_A,V_P), and
w=(w_A,w_P). Let Q_n be the repository's raw finite-interlacing
kinetic laws, with arbitrary tagged initial distributions, and with
increment kernels

    k_n(t,X_A,V_A,w),

independent of BOTH passive position and passive velocity. Assume
common even stable lower and upper bounds with exponent sigma in
(0,2), zero symmetric-truncation drift, and X'=V. The auxiliary
kernel may already be the residual after the original fixed-channel
removal; use its positive lower constant lambda_0 below.

Suppose the tagged laws converge to Q in the actual-law topology,
so tagged positions converge at every deterministic positive time.
At such a time t, suppose the two full tagged spatial marginals of Q
are mutually singular. Then their active spatial projections are
also mutually singular.

Consequently, if Q has the LSP exact spatial classifier
`I=chi(t,X_t)` for dt times Q almost every (t,path), it also has an
exact classifier

    I=chi_A(t,X_A(t))

for dt times Q almost every (t,path). No coefficient-class or Markov
identification of Q is required for this conclusion. The argument
uses a family of finite auxiliary channels in the RAW laws and passes
positive endpoint submeasures, not a conditional Gaussian assertion
about an arbitrary weak realization.

## PGT2. An admissible product channel with arbitrarily large finite rate

Let phi be the standard centered Gaussian density in R^p. Choose an
even nonnegative bounded probability density psi on R^m supported
in `1<=|a|<=2`. Put

    M=sup_(a,z) phi(z) psi(a) |(a,z)|^(d+sigma)<infinity.

For epsilon>0 set

    q_epsilon=(lambda_0/(2M)) epsilon^(-sigma),
    J_epsilon(w_A,w_P)
       =q_epsilon epsilon^(-d)
                    psi(w_A/epsilon) phi(w_P/epsilon).

Then `J_epsilon <= (lambda_0/2)|w|^(-d-sigma)`, it is even, and
its total rate is q_epsilon. Thus it is a fixed admissible finite
channel of every raw law. Its active mark and passive Gaussian mark
are independent. Notice that the Gaussian's unbounded support causes
no problem: its polynomially weighted supremum is finite.

Represent this channel as an independent Poisson driver. The remaining
raw driver still has the required phase dependence. Below the raw
cutoff it is an additive state-independent Levy driver with density
equal to the original additive baseline minus J_epsilon; above that
cutoff it remains a finite state-dependent proposal mechanism. Adding
the independent channel recovers the original raw kernel and the same
recursive raw law. The channel is even and has finite moments, so no
truncation drift is introduced by this splitting.

Let tau be its first jump time and E={tau<=t/2}. Uniformly in n and
the initial tag,

    Q_n(E^c)=exp(-q_epsilon t/2).                     (PGT2.1)

The first passive mark, on E, equals epsilon G with G a standard
Gaussian vector in R^p.

## PGT3. Exact raw Gaussian convolution, without conditioning a limit

Condition on the tagged initial state, all driver times, the first
channel's active mark, and all remaining driver marks except G.
The recursive active trajectory is independent of G: its acceptance
rules involve only active phase and increment marks. Every subsequent
passive increment is independent of G for the same reason; changing
the first passive mark changes passive velocity but never a future
acceptance. Therefore, on E,

    X_P(t)=Z+(t-tau) epsilon G,                       (PGT3.1)

where `(I,X_A(t),Z,tau)` is independent of G in this conditional
construction. The active path and initial tag do not change when G
is varied. Compensation terms give the same identity since the
selected Gaussian channel is even and its passive mean is zero.

For each tag i, its endpoint submeasure restricted to E consequently
has the form

    mu_(i,n)^epsilon(dx,dy)
       = integral nu_(i,n)^epsilon(dx,dz,da)
                    g_(epsilon^2(t-a)^2 I_p)(y-z) dy,
       0<=a<=t/2.                                   (PGT3.2)

Here g_Sigma is the centered Gaussian density with covariance Sigma.
The measure nu is positive and has the same total mass as mu. No
spatial or velocity moment of the initial law is assumed.

## PGT4. The positive convolution components survive weak limits

For fixed epsilon and t, the covariance matrices in (PGT3.2) lie
between `epsilon^2 t^2 I_p/4` and `epsilon^2 t^2 I_p`. The tagged
endpoint measures of Q_n are tight, hence so are their submeasures
mu_(i,n)^epsilon. Their active projections are the same as those of
nu_(i,n)^epsilon. The passive center measures are tight as well:
under the mixture representation, for any R,

    nu(|z|>R) <= mu(|y|>R/2)
                   +P(|epsilon(t-a)G|>R/2),

where the last term is uniformly bounded by the Gaussian tail with
variance epsilon^2 t^2. The a coordinate already belongs to a compact
interval. Thus, after a subsequence for this fixed epsilon,t and
both tags, nu_(i,n)^epsilon converges to a finite positive nu_i^epsilon.

The Gaussian convolution map in (PGT3.2) is weakly continuous on
this compact covariance range. Its limiting submeasure mu_i^epsilon
is dominated by the full tagged endpoint measure mu_i of Q and
satisfies

    mu_i(R^d)-mu_i^epsilon(R^d)
                      <=exp(-q_epsilon t/2).         (PGT4.1)

Domination follows by passing inequalities against bounded continuous
nonnegative functions; the mass identity passes by tightness. There
is no need to identify a first-jump event or an auxiliary count in Q.

Let a_i^epsilon be the active projection of mu_i^epsilon. Disintegrate
nu_i^epsilon over that projection. The resulting conditional passive
density is an average of strictly positive Gaussian densities and
is therefore strictly positive at EVERY passive position for
a_i^epsilon-almost every active position. In particular,

    mu_i^epsilon is equivalent to
                      a_i^epsilon tensor Lebesgue_P. (PGT4.2)

This equivalence, not merely passive absolute continuity, is the key
point of the construction.

## PGT5. Exact tag projection and the remaining lower-dimensional law

If mu_0 and mu_1 are mutually singular, their dominated submeasures
mu_0^epsilon,mu_1^epsilon are mutually singular. By (PGT4.2), this
forces `a_0^epsilon` and `a_1^epsilon` to be mutually singular.
Let a_i be the full active projection of mu_i. Then
`a_i^epsilon<=a_i` and its missing mass is bounded by (PGT4.1).
The common mass of a_0 and a_1 is consequently at most

    2 exp(-q_epsilon t/2).

Sending epsilon to zero proves a_0 perpendicular to a_1. This is a
fixed-time conclusion and permits a separate subsequence for each
epsilon,t. Applied at almost every label-visible time, measurable
disintegration of the time-retaining active tagged occupation measures
supplies the stated Borel classifier chi_A.

Project Q onto (X_A,V_A,I). Its active jump density in the full
filtration is

    k_A(t,omega,u)=integral_(R^p) k(t,omega,(u,z)) dz,

which is even and comparable to `|u|^(-m-sigma)` with constants
`lambda_0 c_(d,m,sigma)` and `Lambda_0 c_(d,m,sigma)`, where

    c_(d,m,sigma)=integral_(R^p)
                           (1+|z|^2)^(-(d+sigma)/2) dz.

Conditional expectation onto the projected filtration gives predictable
characteristics with the same bounds. The change from full to active
symmetric truncation has zero odd compensator, and the continuous
martingale part remains zero. Thus this is an actual m-dimensional
stable kinetic law with the nontrivial initial tag visible from active
position alone.

The conclusion reduces the exact-tag obstruction for the stated raw
coefficient class to that same obstruction in dimension m. It does
NOT by itself follow from a merely stated lower-dimensional classical
Holder theorem, because a converse from that theorem to exclusion of
all such weak actual laws has not been established here. In particular
the case m=1 still contains the open one-dimensional actual-law problem.

## PGT6. Why this does not dispose of general singular pencils

The raw kernel must be independent of passive VELOCITY as well as
passive position. If it depends on passive velocity, changing the
Gaussian mark changes future acceptances; (PGT3.1) then fails. A
general singular matrix pencil can couple its remaining velocity-like
arguments to an active kinetic subsystem. Such a pencil is not covered
merely by counting its active and passive coordinates.

Nor does convergence of normalized matrix pairs justify replacing
rough Borel coefficient dependence on their phase arguments by
dependence on the limiting phase. Arbitrarily fine coefficient
oscillations can retain a vanishing argument. The present theorem is
an exact raw-class reduction with a passed positive convolution
identity, not a freezing argument for nearby singular pencils.
