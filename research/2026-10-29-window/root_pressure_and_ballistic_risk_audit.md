# Independent audit of binary pressure and original ballistic risk

Date: 2026-10-29. Reviewer: /root.
Frozen candidates read in full:

- binary_mixed_spatial_pressure_identity.md, MSP1--7,
  blob 4cbf781c918734d92326e94259ab2e355b5f98ab;
- binary_ballistic_receiver_risk_lower_bound.md, BRP1--5,
  blob b5f2b40f84b05b23586e6f49a4a33140ed94116d.

Verdict: NO_GAP_FOUND within their separate scopes. Neither pays the
positive-age current upper bound or proves the exact Holder theorem.
The reviewer proposed a product-birth pressure calculation in discussion.
The author's stable-tail correction is necessary: the informal suggestion
was not valid for the full stable law at sigma<=1.

## MSP1--2: the auxiliary moment law is explicitly paid

The no-large-jump exponential is bounded on each finite horizon and
solves dL=L_- (kappa da-dN), with expectation one. Under its terminal
density the large jumps vanish, small compensators are unchanged, and
evenness of the removed set cancels drift. Conditional mean one preserves
the entire initial product law. Bounded jumps plus receiving moments give
all velocity moments needed below. This does not preserve the exact
original profile martingale, as MSP explicitly states.

The first two moment equations are p_a+div j=0 and j_a+div P=0; the
bracket enters only the next equation for P. Gaussian scores and velocity
moments control the unexpanded perspective derivatives, allowing weak
age derivatives, integrations by parts and the birth limit.

## MSP3--5: the binary contrast flux survives

For q=p_1,b=q/p,

    (int q^2/p)''=2 int (q_a-bp_a)^2/p
                   +int (2b q_aa-b^2 p_aa).

Insert q_a-bp_a=-div(pc)-p u.grad b and the two moment equations.
The u tensor u terms cancel. Integrating the transport cross terms leaves
-2p((Du)c).grad b. Negating to obtain D'' gives MSP3.2 with the displayed
signs. The two-component variance decomposition gives MSP4.1: Xi is
weighted by b(1-b), but its Hessian contraction does not cancel.

For int p Phi(b), the perspective second variation has coefficient
Phi''/p on (q_a-bp_a)^2. Integration of the transport cross term creates
-2p Phi'''(c.grad b)(u.grad b); this cancels the same part from
Phi'''(P_1-bP):(grad b tensor grad b). The surviving extra term is
p Phi''' Xi:(grad b tensor grad b), exactly MSP4.4.

At centered product birth u=c=Xi=0 and Theta=Theta_r, so the valid
finite-moment curvature is 2 int p grad b.Theta_r grad b. At a symmetric
birth the third moment is zero. A right trace of the bracket source gives
the displayed Cov(I,A_2) derivative; without that trace only the integrated
moment identity is claimed.

## MSP6: the full stable tail changes the initial expansion

Additive stable velocity contributes spatial stable time
A a^(1+sigma)/(1+sigma), directly from the characteristic exponent of
the stochastic integral (a-r)dL_r. Differentiating binary risk under a
common stable spatial semigroup gives int p int(delta_w b)^2 nu(dw)dx;
the linear Lb terms cancel exactly.

Centered ballistic convolution contributes a^2 times the initial
covariance Fisher expression. L1 convolution expansions and bounded
risk-perspective derivatives give the stated combined expansion. For the
two-atom test the initial smoothed densities are Gaussian and the posterior
is a smooth logistic function. These supply integrable fixed directions
for the expansion; no uniform lower bound on a density in the far tail
is assumed.

For sigma<1 the stable term precedes a^2, and the second-order right
difference quotient diverges. At sigma=1 it adds A E_1 to the second
derivative. At sigma>1 the additive leading second-order coefficient
is ballistic, but positive-age full-stable velocity second moments
remain infinite.

## BRP1--2: an original-law persistence region

Splitting actual jumps at scale z gives both larger-jump probability and
smaller-jump L2 maximal probability at most C a z^(-sigma). Symmetry
cancels annular drift. Tail integration gives the conditional beta moment
for beta<min(1,sigma), and multiplication by age bounds ballistic position
error by C a^(beta(1+1/sigma)).

Gaussian translation has L1 distance at most C min(1,|error|/epsilon).
The two partial derivatives of H(p_0,p_1)=p_0p_1/(p_0+p_1) lie in [0,1].
Thus tagged L1 distance bounds risk difference, proving BRP1.3 without
changing the law.

Positive tag masses and a spatial beta moment put fixed mass of both tags
inside one fixed ball. At a ell in [1,2], convolution with the fresh
velocity gives a common positive lower density on another fixed ball.
At epsilon=K ell^(-(1+1/sigma)), actual path error is a small fraction
of this overlap for one sufficiently large fixed K.

## BRP3--4: both rare-source factors are retained

The literal first-receiver channel has rate q_ell proportional to
ell^(-sigma). Earlier selected receivers cost at most q_ell T, and
large departure velocities cost at most p_*/4. Both normalized source
tag masses and spatial moments therefore have constants independent of
ell. This marks original jumps; the subchannel need not itself be even.

Use the original spatial Bayes estimator only as a candidate estimator
on each cohort. Campbell bookkeeping and first-birth multiplicity at most
one bound the summed cohort optimal risks above by original total risk.
Their lower contribution is source rate ell^(-sigma) times age width
ell^(-1), namely ell^(-(sigma+1))=K^(-sigma)epsilon^sigma.

There is no invalid posterior comparison across conditioning events and
neither rare factor is removed. The resulting floor at every small epsilon
is compatible with OLU's logarithmic upper rate. It forbids a faster-than-
sigma power upper rate under these hypotheses; no such upper estimate has
been established for the sharp family.
