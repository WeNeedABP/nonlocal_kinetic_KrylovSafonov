# Adapted Gaussian completion on the actual clock, with its exact reset cost

Date: 20 November 2026. Author: `/root/kinetic_mollification`.
Identifier: **AGC34**, version 2.
Status: exact auxiliary observation identity and source-weighted lower
bound. The interval reset recreates a rough complementary matrix action;
no unrestricted regularity conclusion is claimed.

## 1. Prior-route check and the new narrow question

Targeted repository searches for Gaussian/covariance/bracket completion,
quadratic variation and adapted observations found earlier intensity
completion and covariance-potential work, but no exact copy of the
adapted Gaussian kernel below. The related full/small intensity-completion
routes retain their fidelity/reset obligations; the present observation
does not remove those obligations merely by changing representation.

The signed Hellinger Hessian identity is NOT new here: MHD27,
`research/2026-11-17-morning-continuation/notes/joint_current_matrix_hellinger_covariance_divergence.md`,
exact blob `c2e0d07b80642e25a6ac6931f9572e9bb28002da`, already has that
identity and its covariance-space divergence. The source was read fully.
It also proves the geometric-density common-score bound without a log,
but its covariance divergence is not automatically a physical age
derivative. The present note tests a DIFFERENT observation that cancels
the original matrix action pathwise.

## 2. Exact continuous-martingale lemma

Let M_s be an R^n-valued continuous martingale, M_0=m0, with predictable
quadratic-variation matrix B_s=<M>_s, B_0=0. Assume deterministic positive
matrices Gamma and C0 and a number c>0 satisfy

    0<=B_s<=Lambda Gamma,
    C0=(Lambda+c)Gamma,
    Sigma_s=C0-B_s.                                      (A1)

All matrices in this note are ACTUAL Gaussian covariances. Thus
`c Gamma<=Sigma_s<=C0`. Let gamma_Sigma denote the corresponding
Gaussian probability density. Then, pointwise for every y,

    E gamma_(Sigma_s)(y-M_s)=gamma_C0(y-m0).              (A2)

One rigorous proof uses characteristic functions. For every real xi,

    exp(i xi dot(M_s-m0)+(1/2)xi^T B_s xi)

is a complex exponential martingale. Its modulus is bounded by the
deterministic number exp(xi^T C0 xi/2), so localization removes without
an integrability gap. Multiply its expectation by
exp(-xi^T C0 xi/2) and use Fourier uniqueness. Both sides of A2 are
continuous densities, with domination supplied by Sigma_s>=c Gamma,
so equality of measures implies the pointwise assertion.

Equivalently, Ito applied to the random kernel gives

    d gamma_(Sigma_s)(y-M_s)
       =-grad_y gamma_(Sigma_s)(y-M_s) dot dM_s.         (A3)

The `(1/2)dB:D2` from the centre is exactly canceled by the covariance
decrement `dSigma=-dB`. Sigma depends only on the PAST actual bracket;
no actual future coefficient is revealed to justify this identity.

An independent standard Gaussian G produces an observation
Y_s=M_s+Sigma_s^(1/2)G. The variable G is independent of the complete
latent path, while Sigma_s is allowed to depend on that path. Equation
A2 says that Y_s has the fixed Gaussian law N(m0,C0). It does NOT say
that M_s conditioned on its bracket is Gaussian.

## 3. Original kinetic clock and the variance normalization

Condition on the actual exogenous stable clock on an interval [t0,t1].
Write

    D_u=((t1-u)I,I)^T,
    Gamma=int_(t0,t1] D_u D_u^T dS_u.                   (A4)

The original same-law filled Stein construction makes the forecast
phase martingale

    M=(X+(t1-t)V,V)

continuous on the completed graph. During an original Q mark at physical
u, fraction s in [0,1] has velocity bracket

    d<W>_s=Q A_s ds,       lambda_* I<=A_s<=Lambda_* I.

In variance amount eta=Qs, this is A_eta deta. Therefore the actual
forecast bracket is

    dB=D_u A_eta D_u^T deta,
    B<=Lambda_* Gamma.                                  (A5)

The exogenous Q is not itself the transported actual covariance matrix.
Choose C0=(Lambda_*+c)Gamma and use A1--A3 conditionally on that original
clock. The original matrices A_eta, incoming rows, latent histories and
receiving endpoints are untouched. The conditional martingale statement
requires the genuine causal clock/Stein lift already constructed in the
repository; it is not inferred by conditioning an arbitrary martingale
on its future bracket.

Stopping at a true original source exit is permitted if the full exit
mark and its true endpoint are retained first. The stopped forecast is
then continued constantly (equivalently its physical phase moves
ballistically after the stop). Its bracket still obeys A5. Any subsequent
removal of exited populations costs their actual bounded-feature mass;
it must not be inserted as a fictitious killed receiving value.

## 4. A global inverse-height lower bound, without source independence

Let U_s>=1 be any integrable height variable, possibly correlated with
M_s and B_s. Put m=E U_s, F(U)=U^(-p), p>0, and

    n(y)=E[U_s^(-p) gamma_(Sigma_s)(y-M_s)].

No martingale assumption on U is needed for the next inequality. Let
K=gamma_(Sigma_s)(y-M_s) and
Kmax=(2pi)^(-n/2)det(c Gamma)^(-1/2). Since 0<K<=Kmax, Holder gives

    E K^(1/(p+1))
       <= n(y)^(1/(p+1)) m^(p/(p+1)),
    E K^(1/(p+1)) >= (E K) Kmax^(-p/(p+1)).

Together with A2 this proves the GLOBAL lower bound

    n(y)>=m^(-p) gamma_C0(y-m0)^(p+1)/Kmax^p
         =c_(p,n,c,Lambda) m^(-p)
                       gamma_(C0/(p+1))(y-m0),          (A6)

where exactly

    c_(p,n,c,Lambda)
      =(c/(Lambda+c))^(np/2)(p+1)^(-n/2).               (A7)

For the kinetic clock this holds on each original clock fibre with its
ACTUAL conditional mean m(clock). An unconditional original height/source
bound must not be silently substituted for that conditional mean.
One legitimate annealed use is to retain m(clock), or to remove clocks
where it exceeds a threshold using Markov's inequality on its genuine
unconditional expectation. A simultaneous good-clock event for two
carriers must pay the union of both such deletions and the Gramian event.

In particular, if the structural good-clock event has probability rho,
an unconditional mean bound alone forces the threshold to be of order
m/rho in order to retain a fixed fraction of that event. The resulting
coarse mass in A6 has order rho^(p+1)m^(-p), not rho m^(-p). For two
carriers the analogous two thresholds and actual minimum/common mass
must both be kept. Replacing inverse powers by exponential features
does not remove this issue: a direct Markov/height cutoff gives a factor
of order exp(-C kappa m/rho). These are source-conditioning costs, not
properties of the Gaussian algebra. A genuinely stronger conditional
height estimate would be needed to improve them.

Two initial centres whose normalized Gamma-distance is bounded have a
common Gaussian core in A6. Thus A6 supplies an explicit actual-channel
coarse component for two different original carriers when their mean
height bounds and good-clock event are honestly available. It does not
identify their original endpoints with their noisy observations.

## 5. Exact coloured current and the lost Fisher reserve

For an actual bounded arithmetic-height martingale U, write its continuous
cross bracket with M as d<U,M>=h_s ds on any dominating operational
measure; include its orthogonal bracket and revelation Bregman source.
Product Ito with A3 gives

    d E[F(U_s)gamma_(Sigma_s)(y-M_s)]
       =-E[F'(U_s) h_s dot grad_y gamma_(Sigma_s)(y-M_s)]ds
                       +E[gamma_(Sigma_s)(y-M_s)dB_F]. (A8)

The original rough matrix action has disappeared. The signed height
current has NOT disappeared, and the old positive matrix Fisher has
also disappeared. Hence the local source/Fisher square completion from
the fixed observer cannot simply be imported into A8.

For a concrete one-mark variant, use heat matrices

    C_s=C_initial-(Q/2)int_0^s A_l dl+hQ s I,

so the observed equation has common diffusion hQ Delta n, the original
height current and birth. For finite-k power overlap the matched current
completion needs a structural h of at least order
`[p(k+1)/(p+1)]Lambda_*/2`. The outgoing covariance then retains the
actual matrix deficit and added hQ. Removing that residual at the
endpoint is a genuine frame debit; keeping it creates observation memory.
This is a scope diagnostic, not a claimed monotone entropy theorem.

## 6. The exact interval-reset defect

For a fixed launch t0, Sigma_s in A1 retains the accumulated past bracket
deficit. It does NOT shrink merely because an unrelated future observation
lag goes to zero. Such a persistent observer cannot be inserted on the
native fine face.

Resetting the construction on each interval [t,t+r] repairs that one
point: the entire reference Gamma_(t,r) shrinks as r decreases. But the
reset has a precise cost. Hold the common terminal time t+r fixed and
delete an initial actual bracket element D A D^T deta. Its reference
upper clock element is (Lambda_*+c)D D^T deta, so the residual covariance
changes by

    dSigma_reset=-D[(Lambda_*+c)I-A]D^T deta.           (A9)

The complementary matrix `(Lambda_*+c)I-A` is elliptic and bounded but
retains the original measurable source dependence. Thus the reset
introduces a new rough matrix antiheat action. Its posterior coefficient
covariance cannot be discarded. The fine reset and pathwise diffusion
cancellation cannot both be declared costless.

Equivalently one can add a co-adapted independent Brownian noise with
that complementary covariance. The SUM then has deterministic bracket
(Lambda_*+c)Gamma and the Gaussian reference law. The difference between
the original process and the completed reference is still real and needs
fidelity/communication control. This is the continuous-clock analogue
of the repository's existing intensity-completion tradeoff.

The next executable question is whether an interval-reset family can pay
A9 by the SAME native height source, perhaps using a signed common-terminal
functional. A6 offers a precise coarse component for that task; A8 and
A9 are the two obligations it must keep. No new density for the original
law, zero-reset-cost rectangle, or target proof follows from this note.

Version 1, exact blob 16bc7316976bbf57bbcc910d694dd47bf6f39101, is preserved
under `../versions/mollification_adapted_gaussian_completion_and_reset_16bc731.md`.
Its independent auxiliary-scope audit is
`../audits/challenge_audit_adapted_gaussian_completion.md`, blob
8699348b06b6da5f826a1b0ff57dc271a41969ef. Version 2 adds only the explicit
rare-clock mean diagnostic in Section 4; A1--A9 and their proof are unchanged.
