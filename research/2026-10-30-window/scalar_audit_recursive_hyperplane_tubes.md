# Independent reconstruction of the recursive critical and Osgood tube estimates

Date: 2026-10-30. Reviewer: /root/scalar_defect.
Verdict: **NO_GAP_FOUND** in the frozen CHP and RFT statements below.
The future-block recurrence is /root/fixed_cutoff's argument; the
variable-intensity exponential barrier is /root's proposal. This review
reconstructs both. A separate backward-damage counting idea suggested by
the reviewer was not used in the candidate proofs and is not needed here.

Frozen sources reviewed in full:

- CHP, cutoff_critical_hyperplane_power_tubes.md,
  d885a1eb4c01ea6e3e50e361d8bba15be051d3f6.
- RFT, cutoff_recursive_osgood_hyperplane_tubes.md,
  1fbac54d53cbebf209b6cfb4a10830b68067d2d5.
- QCG, root_quantitative_critical_hyperplane_tubes.md,
  a15310896cf7bc4c89125095f8cec0cc35b46ea9.
- QOG, root_quantitative_osgood_hyperplane_tubes.md,
  d43e0ac87aa2b01ff3529dcd2cf30e3a50b2ce1d.

The earlier complete SHP review is scalar_audit_sparse_moving_hyperplanes.md,
d3c20fbad635dd19e220edddb4f70904443b73f1, on SHP
11169960ee326f45097f1dff5d8167f3aad8ee2a. The full OGE concave scale proof,
6fa56e417fc3a90e7a047da6b17eb67fa15a3cd1, and the complete PWI source,
1d762b3b0f152ea96e8d4ef8a0125599f144223c, were also read. Their exact
actual-law, modulus and stopped-current hypotheses remain in force.

## RTA1. The conditional trial survives every retained past

At a deterministic terminal time t, the carrier E and its normal/center
fields are fixed. The original SHP trial selects its reference and sign
using only the history at t-h. All constants are uniform in that history,
the initial phase and the absolute center value. The partial-carrier
reference does not evaluate a field outside E. If there is no reference,
the good path lies in a ball disjoint from E and is already outside the
tube event.

The desired one-jump lower probability is c_0 q, where q=h R^(-sigma).
The added-reset loss is at most Qh. RFT's condition
Q R(h_0)^sigma<=c_0/4 and monotonicity of R ensure that this loss is a
fixed small fraction of q at EVERY later trial scale. CHP's fixed
critical scale has the same property. The success probability is
therefore at least c_* q under every retained past. No conditional
no-reset law is substituted for the actual law.

There is no Markov assertion in applying this uniform bound again at a
later deterministic time. The predictable stable characteristics and
the bounded reset rate remain the same structural class after retaining
all past information. The terminal geometric fields are unchanged.

## RTA2. The infinite future union is a valid pathwise inclusion

After a successful trial ending at t-theta h, divide the remaining
interval into blocks

    I_k=[t-h theta^(k+1), t-h theta^(k+2)], k>=0.

The weights

    w_k=(1-theta^(1/(2sigma))) theta^(k/(2sigma))

sum to one. If every block's velocity oscillation from its left endpoint
is at most delta R w_k, the sum of all intervening endpoint increments,
and every partial block excursion, is at most delta R. This controls the
whole future before t. Cadlag V has a left limit at t, and the stable and
reset compensators are absolutely continuous in time, so there is no
jump at this deterministic t. The same bound includes the endpoint.

SHP's geometry thus gives

    G_epsilon intersect A_h subset union_(k>=0) D_k

whenever R>=4epsilon. No independence or disjointness is asserted.

At the left endpoint of block k, the stable maximal bound and the
probability of any reset give

    P(D_k | F_left)
      <=C h theta^(k+1)(delta R w_k)^(-sigma)+Qh theta^(k+1)
      <=K q theta^(1+k/2).

Here theta<=1/16 and sigma<2 imply
1-theta^(1/(2sigma))>=1/2. The bound depends on the ORIGINAL R and q;
it requires no comparison with R at the smaller future scale. This
distinction is what makes the variable-q extension valid.

## RTA3. Both conditional factors in the recurrence are justified

Write h_j=h_start theta^j. The success event A_j is measurable at
t-h_(j+1); the future event D_k ends at t-h_(j+k+2). If deterministic
numbers U_l bound the conditional terminal tube probabilities for all
l>j and every retained history, then the tower property gives

    P(A_j^c intersect G | F_(t-h_j)) <=(1-a_j)U_(j+1),

where a_j=P(A_j|F_(t-h_j)). For each k, first condition at the END of
the damaging block and apply U_(j+k+2). Then condition at its LEFT
endpoint, where A_j is already measurable, and apply its maximal bound:

    P(A_j intersect D_k intersect G | F_(t-h_j))
      <=U_(j+k+2) P(A_j intersect D_k | F_(t-h_j))
      <=a_j K q_j theta^(1+k/2) U_(j+k+2).

The resulting nonnegative sum is exactly RFT3.1. This avoids replacing
the actual future by an independent copy and does not condition the
noise characteristics on the future tube event.

## RTA4. The two finite barriers close with the displayed constants

For CHP, p_*=c_*q<=1/2 and r=1-p_*/4 give r>=7/8. If theta<=1/16,

    r^(-2)/(1-sqrt(theta)/r) <=64/35<2.

Thus CHP5.1 makes the normalized future sum S_r<=1/2. The coefficient
(1-a)/r+a S_r decreases in a and is at most

    (1-p_*)/(1-p_*/4)+p_*/2 <=1-p_*/4.

The capped barrier U_j=r^(N-j), U_j=1 for j>=N, satisfies every ratio
bound even when j+k+2 crosses N: the uncapped exponential is then at
least one. There are only N induction steps; the infinitely many later
indices all have the trivial terminal bound one. This proves r^N.
Since N=floor[sigma log(R_0/(4epsilon))/log(1/theta)]+1, the stated
power exponent and its lower bound c(1+H)^(-(1+sigma)) follow.

For RFT set a_*=c_*/8 and

    U_j=exp[-a_* sum_(l=j)^(N-1) q_l],  j<N.

The first ratio is exp(a_*q_j), while every later ratio is at most
exp[a_*q_0(k+2)], including after the finite boundary. RFT4.1 makes

    S_j <= K q_j theta exp(2a_*q_0)
                 /[1-sqrt(theta)exp(a_*q_0)] <=1/2.

The normalized recurrence decreases in the actual success probability.
At its smallest allowed value c_*q_j, use a_*q_j<=1/16 and
exp(z)<=1+2z to obtain

    (1-c_*q_j)exp(a_*q_j)+c_*q_j S_j
      <=1-c_*q_j/4 <=1.

This proves the claimed exponential of the accumulated intensity.
No monotonicity of q_j is used.

## RTA5. The shifted lattice and all logarithmic rates match the integral

For fixed u=log(1/theta), Tonelli gives the exact identity

    integral_0^u sum_(j>=0,b+ju<=log(h_0/h_epsilon))
                 q(h_0 exp(-b-ju))db = J_epsilon.

Hence one deterministic offset captures at least J_epsilon/u. Since
R is continuous and nondecreasing, the retained radii form precisely
one finite initial sequence, up to an irrelevant endpoint. Positivity
of J implies a nonempty selected sequence. Conditional initial data
can be integrated after applying the barrier. This proves
exp[-(a_*/u)J_epsilon], without a square-root loss or a monotone Riemann
sum assumption.

The full OGE concave construction supplies the admitted R and divergent
J. For q(h)=A^(-sigma)[log(e/h)]^(-beta(1+sigma)), integration gives
J comparable to log(1/epsilon)^(1-beta(1+sigma)) below the endpoint and
to loglog(1/epsilon) at the endpoint. At the m-fold logarithmic endpoint,
J is comparable to log_(m+1)(1/epsilon), so exponentiation gives
[log_m(1/epsilon)]^(-c). All comparisons are at fixed sufficiently small
scales; constants retain the modulus data and the fixed m. These are
exactly RFT6's claims.

## RTA6. A sharper conditional covariance consequence

This is an additional deduction, not a correction to the weaker valid
CHP6 exponent. Retain precisely CHP6's complete stopped-current scope,
bounded pre-stop velocities, divergence budget, and the uniformly
critical selected normal/center fields on E_z={det C_v<z}.

At each such conditional fiber the selected variance is <=z^(1/d).
Choose epsilon=sqrt(2) z^(1/(2d)). At least half of EACH low-determinant
fiber lies in its selected tube. Therefore, retaining the factor
mu(E_z) in Chebyshev and absorbing it,

    mu(E_z)<=2 [mass in the selected epsilon-tube]
            <=C z^delta,      delta=kappa/(2d).      (RTA6.1)

The stopped tube mass is bounded by the full actual-law tube probability
before integrating over the fixed time strip. The same restricted
geometric selection premise is required; arbitrary Borel conditional
normals do not satisfy it automatically.

PWI's exact determinant split now yields

    mu(A)<=C |A|^eta,   eta=delta/[(d+1)delta+1].     (RTA6.2)

One also obtains an ordinary density f on the observation strip with

    f in L^q,       1<q<1+delta/(1+d delta).         (RTA6.3)

Indeed the determinant tail implies int f(det C_v)^(-b)<infinity for
b<delta. Put a=d(q-1) and b=a/[d(1-a)]; the stated range is exactly
a<1 and b<delta. The factorization

    f^q=[f^((d+1)/d)(det C_v)^(1/d)]^a
        [f(det C_v)^(-b)]^(1-a)

and Holder's inequality combine the PWI bound with this negative moment.
The zero-determinant mass vanishes by (RTA6.1); PWI's singular-part
conclusion then removes the singular projected measure. All endpoint
sources are those of the COMPLETE stopped current, retained before
restricting to the observation strip.

For a general RFT tube modulus F, the same half-fiber observation gives
the exact sharper relation

    mu{det C_v<z}<=2 F(sqrt(2) z^(1/(2d))),

with the fixed time-strip factor included in F. It preserves the
explicit Osgood logarithmic types. These improvements do not remove the
uniform geometric-selection hypothesis and do not settle the unrestricted
measurable-row Holder problem.
