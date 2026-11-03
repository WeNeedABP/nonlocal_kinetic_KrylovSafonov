# Uniform first spatial-passage moments for an actual scalar kinetic law

Date: 2 November 2026. Author: `/root/trace_geometry`.
Status: complete candidate; independent audit requested.
This addresses one concrete gate in the proposed first-meeting argument.
It is a statement about the unchanged actual predictable row. It does not
assert a complete sharp-anchor contradiction or a higher-dimensional
meeting theorem.

## FPM1. Statement

Let D be continuous, W cadlag, D'=W, and suppose W has no continuous
martingale part, zero drift in the symmetric truncation convention, and
predictable increment-even jump density

    lambda |w|^(-1-sigma)<=K_t(w)<=Lambda |w|^(-1-sigma),
    0<sigma<2.                                         (FPM1.1)

The row may depend on the whole actual past. Assume conservativity on
every finite horizon. Start from D_0>0 and W_0 in R, and define

    tau=inf{t>=0:D_t=0},
    r(d,w)=|d|^(1/(1+sigma))+|w|,       R_0=r(D_0,W_0).

There exist structural beta in (0,min(1,sigma)) and C<infinity such that

    E tau^(beta/sigma)
       + E sup_(0<=t<=tau) r(D_t,W_t)^beta
                          <=C R_0^beta.             (FPM1.2)

In particular tau is almost surely finite. The same assertion holds
conditionally after any stopping time with D>0, with its actual current
radius on the right. Reflection gives the corresponding assertion when
D_0<0. No Markov property or regularity of K is used.

The proof below has two components: a one-scale crossing event with
uniform positive original probability, and a small-power renewal bound.
The finite original horizon version follows by appending fresh stable
noise after that horizon solely for this hitting estimate. This extension
does not assert that an original sharp U remains a martingale afterwards.

## FPM2. A fixed selected source pattern has a legitimate conditional law

We give the source-law detail because conditioning a future event does
not in general preserve a compensator.

Fix a current stopping time and an F_current-measurable radius R>0.
During the next h R^sigma units of time mark the original jumps with
fresh independent uniforms, selecting the finite EVEN channel

    J_R(w)=(lambda/2)|w|^(-1-sigma)
                       1_(K_* R<=|w|<=2K_* R).       (FPM2.1)

Here h and K_*>1 will be structural constants. Conditional on the
starting history, its selected marked jump measure is a Poisson random
measure with deterministic intensity J_R(w)dw dt, relative to the FULL
enlarged filtration. One direct proof uses, for each finite partition of
the band and deterministic future time intervals, the bounded exponential
compensated products with factors in [0,1]. Their conditional expectations
give exactly the Poisson Laplace functional, including independence of
future selected increments from the current full history. Approximation
by these partitions gives the marked assertion. The same argument works
at the stated stopping time, conditioning on its chosen radius.

Let E_R be the event that there is exactly one selected negative jump in
the first quarter of this interval, and no other selected jump anywhere
in the interval. Its conditional probability is the structural number

    p_src=(q_* h/8)exp(-q_* h)>0,
    q_*=(lambda/sigma)[K_*^(-sigma)-(2K_*)^(-sigma)]. (FPM2.2)

Indeed integral J_R=q_* R^(-sigma), and half that rate is negative.

Under the explicitly conditioned probability P(.|E_R,starting history),
the UNSELECTED jump compensator is still K_t-J_R. To verify this, the
density process of E_R is its selected-Poisson conditional probability
divided by p_src. It is bounded by 1/p_src, and is a martingale whose
jumps occur only at selected events; between them it has its usual
compensating finite variation. It has no continuous martingale part.
Every compensated unselected jump test has zero quadratic covariation
with this density. The product rule and Bayes' formula therefore keep
that test a local martingale under the conditioned law. Localization
gives the assertion for all compensated small-jump tests as well.

This is the exact reason conditioning E_R is legal here. It is not an
appeal to independence of residual controls from the selected source.
Those controls may respond to the entire selected history. Pointwise
evenness nevertheless gives

    (lambda/2)nu<=K_t-J_R<=Lambda nu,

and its symmetric truncation drift is zero. The finite selected jump
sum can be removed without a drift correction, since J_R is even.
Thus, under the conditioned law, W is its actual residual velocity plus
the one selected jump prescribed by E_R.

## FPM3. A uniform one-scale chance to cross

Suppose at the trial start

    0<D<=R^(1+sigma),        |W|<=R.

Choose h in (0,1/4] sufficiently small that

    Lambda h[2/sigma+8/(2-sigma)]<=1/2.             (FPM3.1)

Choose K_*=8/h+4. Under the conditioned law of FPM2, the probability
of any unselected jump larger than R during the trial is at most
2 Lambda h/sigma. The compensated residual jumps of size at most R
form a square-integrable martingale with conditional bracket at most

                     2 Lambda h R^2/(2-sigma).

Doob's inequality bounds the probability that its supremum exceeds R
by 8 Lambda h/(2-sigma). Consequently, with conditional probability at
least one half, there are no residual jumps larger than R and the
residual velocity displacement stays within R throughout the trial.

On this event W lies between -2R and 2R before the selected jump. That
jump occurs by h R^sigma/4 and has size in [-2K_*R,-K_*R]. Afterwards

                         W<=-(K_*-2)R.

Position is continuous. Its value at the end of the whole trial is at most

    R^(1+sigma)[1+h/2-(3h/4)(K_*-2)]<0.

It therefore crosses zero during the trial. Returning to the ORIGINAL
probability, without retaining any conditioning afterwards, gives

    P(tau<=current+h R^sigma | current history)>=p_0,
    p_0=p_src/2>0.                                  (FPM3.2)

This is uniform over the actual predictable row, the current history,
and the radius. The auxiliary conditioning was used only to prove an
original-law event probability. Every renewal step below uses the original
process with no changes to its row.

## FPM4. Small powers make the failed-trial radius contract in expectation

The ordinary large-jump/small-martingale split, using evenness, gives
for every current radius R and every u>0

    P(sup_(0<=t<=hR^sigma)|W_(current+t)-W_current|>uR
                                   | current history)
                  <=min{1,C Lambda h u^(-sigma)}.   (FPM4.1)

Fix beta_0 in (0,min(1,sigma)). Let B be the maximum normalized radius
over this full trial:

    B=R^(-1) sup_(0<=t<=hR^sigma) r(D_(current+t),W_(current+t)),

where R is the ACTUAL starting radius r(D_current,W_current). Thus B>=1.
Writing M for the normalized velocity-displacement maximum, transport
gives

    B <=[1+h(1+M)]^(1/(1+sigma))+1+M <=C_h(1+M).

Integrating FPM4.1 yields E[B^beta_0|history]<=C_0. For 0<beta<=beta_0,
concavity of x->x^(beta/beta_0), on x>=1, implies

    E[B^beta-1|history]
       <=(beta/beta_0)E[B^beta_0-1|history]<=C_1 beta.          (FPM4.2)

Let R_next be the radius at the trial end on the event no hit has occurred,
and zero otherwise. FPM3.2 and FPM4.2 give

    E[R_next^beta | history]
       <=R^beta[P(no hit)+E(B^beta-1|history)]
       <=(1-p_0+C_1 beta)R^beta.                    (FPM4.3)

Fix once beta in (0,beta_0] small enough that C_1 beta<=p_0/2, and if
necessary reduce it so beta<sigma. Put rho=1-p_0/2<1. This beta is
structural, although it may be quantitatively very small.

## FPM5. Adaptive trials, finite accumulation, and both moments

On the ORIGINAL process set theta_0=0. Whenever theta_n<tau, let

    R_n=r(D_(theta_n),W_(theta_n)),
    theta_(n+1)=min{theta_n+h R_n^sigma,tau}.

After a hit set all subsequent R_n=0 and theta_n=tau. These are stopping
times: each prospective duration is measurable at its trial start.
The conditional argument above gives

    E R_n^beta<=rho^n R_0^beta,
    E sum_n R_n^beta<=R_0^beta/(1-rho).             (FPM5.1)

There is no unaddressed infinite sequence of ever-shorter trials. On an
infinite unsuccessful sequence, FPM5.1 makes sum R_n^beta finite almost
surely, hence R_n->0. Since sigma>beta, sum hR_n^sigma is then finite.
Let theta_infinity be this finite accumulated time. Continuity of D gives
D_(theta_infinity)=0, so it is a genuine hit. Conservativity rules out a
missing state at that finite time.

The first hit of zero by the continuous D starting positive is predictable
(announce it by its first entries into shrinking positive levels). The
dt jump compensator gives no velocity jump at such a predictable time.
In the accumulation case W therefore also has its limiting value zero
there. No post-hit velocity overshoot is being discarded.

Since beta/sigma<1,

    tau^(beta/sigma)
       <=h^(beta/sigma) sum_n R_n^beta.             (FPM5.2)

The maximum radius before the hit is bounded, to the beta power, by the
sum of the corresponding full-trial maxima R_n^beta B_n^beta. Their
conditional expectations are at most (1+C_1 beta)R_n^beta by FPM4.2.
Sum FPM5.1 to obtain FPM1.2. The same reasoning after a stopping time
proves the claimed conditional version.

## FPM6. The precise first-meeting estimate for the sharp-profile route

For two independent scalar original particles, D=X-X' and W=V-V'
again satisfy FPM1.1, with doubled structural bounds. Their rows may
depend on their respective full histories. In particular, when their
initial velocities coincide and their spatial separation is d>0,

    E|W_tau|^alpha
       <=C^(alpha/beta) d^(alpha/(1+sigma)),
                        0<alpha<=beta.             (FPM6.1)

This follows by Lyapunov/Jensen from FPM1.2. The coefficient is
exp(C_* alpha), with C_*=log(C)/beta structural. The estimate does not
itself assert that this number is less than one at a particular sharp
anchor normalization.

For a finite original horizon T, append any conservative even stable
velocity law after T only to obtain the uniform hitting estimates.
The actual path before T, its first-hit event there, and its original U
martingale up to T are unchanged. FPM1.2 implies

    P(tau>T)<=C R_0^beta T^(-beta/sigma),

and, for 0<alpha<beta, Holder gives

    E[1_(tau>T) r(D_T,W_T)^alpha]
       <=C R_0^alpha (T/R_0^sigma)^(-(beta-alpha)/sigma).
                                                            (FPM6.2)

Thus the first-meeting escape contribution to a globally sharp
same-time alpha modulus vanishes as T grows, uniformly over all such
actual finite-horizon laws. No unproved persistence estimate is needed.

If original profile martingales have been realized from the two starts,
optional sampling at tau wedge T and the same-time modulus give the
corresponding spatial-to-velocity Holder comparison after paying the
escape term. Turning it into a contradiction for the exact research
target still requires the correct sharp-metric normalization, a legal
two-anchor/common-velocity initialization with its exact first-order
deficit constant, and its interaction with any anisotropic metric weight.
Those constants cannot be erased by rescaling. For d>1, hitting one
projected position coordinate does not make the other position coordinates
equal, so FPM6.1 is not an all-dimensional communication theorem.

## Sources and distinction from inherited estimates

The source-pattern proof is a finite-channel version of the repository's
actual thinning and density-product calculus (TCR2/LSP2). LON's fixed
three-reset construction already gives a positive original near-meeting
event on a fixed scale. BPT/CPT give conditional weighted crossing
potentials. The small-power adaptive-radius renewal in FPM4--5 is the
specific first-passage moment argument supplied here; it does not import
the constant-row self-similar persistence law of an integrated Levy process.
