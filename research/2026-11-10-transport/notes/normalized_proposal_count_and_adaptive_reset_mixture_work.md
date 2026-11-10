# Normalized proposal counts and native work for adaptive reset mixtures

Date: 2026-11-10 UTC. Authors: /root and /root/old_prior_current.
Abbreviation: **NPC**.
Status: auxiliary same-law native and cohort lemma; independent audit requested.
The filtered source is retained explicitly. No communication or copied-current
closure is claimed.

CAV absorbs a curvature-adapted finite reset into the original folded loss.
This note weights that SAME actual law by its normalized proposal count.
The resulting estimate is uniform in the finite reset rate. It supplies
full native field work for the ordinary/recent mixture without a likelihood
factor. HST's observation comparison then applies, but its source payment
remains restricted to observations invariant under the reset.

## 1. Actual law, full proposal clock and true exit

Use CAV's bounded receiver B_R, fixed horizon T, and an actual even RRP
base row. Fix alpha, its classical approximation j, and a finite M>=1.
The adaptive tolerance is

    delta(t,x,v)=c A_W(t,x,v)/M,     0<c<c_lambda/4.           (NPC1)

Use either the normalized safe filter or its unnormalized version.
The filter accepts only the same CLOSED raw fold branch and H_y<=H_v+delta.
At zero acceptance mass it is inactive. At A_W=0 the tolerance is zero,
with the zero-curvature convention in CAV.

Construct the finite interlacing using a rate-M proposal Poisson clock.
A rejected or inactive proposal is recorded as a null jump. Its full
receiving probability kernel P_t sends to the accepted receiver when
active and otherwise stays at the incoming state. For an unnormalized
filter, include its ordinary rejected mass in this same null receiver.
Thus, on the physical state,

    J_t=M(P_t-Id).                                          (NPC2)

The proposal clock is a genuine external clock of intensity M in the
complete filtration; acceptance can depend on the observed path, field
and coefficients, but not on an unobserved initial tag. Null proposals
must be counted. The actual nonnull rate need not be M.

Let N be the FULL proposal count and N^tau_t=N_(t cap tau_j), including
a proposal that causes the true exit. Let F be the actual stopped clipped
field, I its immutable initial bit, and G=|F-I|. Before the exit write
H=min(W,1-W). Raw and clipped fields at an exiting receiver are their
actual postjump values; after exit F is frozen. The physical process and
the full proposal count may continue.

All time integrals of native work below are live integrals. Count weights
there mean their predictable values. CAV's pointwise inequality supplies
an increasing folded clock K with

    dH=dM^H-dK+(h_j+eta_alpha(t))dt,
    dK >= c_1 A_W dt + J|Delta W|dt,       c_1>0,             (NPC3)

where eta_alpha is CPB's paid O(alpha^2) forcing. Uniformly in finite M,

    E K_T + sup_t E G_t <= C_(T,R) alpha+o_j(1),
    ||O_j||_2 <= C_(T,R) alpha+o_j(1).                      (NPC4)

Here O_j includes the TRUE terminal raw overshoot. The same bounded-receiver
base-driver estimate gives the corresponding maximal velocity beta-moments.
These are CAV/PFA statements on the new law, not transfers from an old law.

For every fixed integer k,

    sup_(M>=1) E(1+N_T/M)^k <= C_(T,k).                     (NPC5)

For example E(N_T/M)^2=T^2+T/M. None of the arguments below assumes that
N is independent of the trajectory or of its field values.

## 2. The normalized count pays the full folded clock

Apply the jump product rule to (N^tau/M)H. A proposal contributes its
TRUE postproposal H, including null proposals. Its predictable receiving
term is

    P_t H = H + JH/M
          <= G + (2c/M) A_W.                              (NPC6)

The inequality uses H<=G and the exact adaptive identity
JH+J|Delta W|<=2c A_W. At an exit, the same raw postvalue is retained;
there is no interior-only replacement.

The terminal negative part is bounded by (N_T/M)O_j. Hence NPC4--5,
Cauchy--Schwarz, and the unweighted paid A_W and G give

    E int_0^(T cap tau_j) (N^tau_(t-)/M) dK_t
                                  <= C_(T,R) alpha+o_j(1). (NPC7)

The weighted deterministic forcing is paid by E N_t/M<=T.
The initial weighted term is zero. The constant in NPC7 is independent
of M; the receiving contribution in NPC6 uses the NORMALIZED proposal
intensity, not an estimate of N by a deterministic cap.

In particular, with A_t=1+N^tau_t/M, the raw curvature, original transport,
base collision and actual filtered absolute jumps obey

    E int A_(t-) [A_W+|TW|+|L_base W|+J|Delta W|]dt
                                  <= C_(T,R) alpha+o_j(1). (NPC8)

The pointwise original equation pays |TW| by h_j+C A_W.
The even base pays its own collision in the same way, and NPC3 pays the
new J drift. Thus the full actual raw drift is included.

## 3. Clipping, near-bit error and the actual jump square

For either convex clipping overshoot p_k(W), apply the same product rule.
Its receiving term P_t p_k(W_post) is NONNEGATIVE on the other side of
the identity. Dropping that term gives the weighted clipping compensator
bound from the terminal weighted overshoot and NPC8. The paired even
base still controls the centered clipped curvature; the added J clipping
remainder is also nonnegative. Consequently

    E int A_(t-) A_f dt
      + E int A_(t-) d TV(B^F)_t
                                  <= C_(T,R) alpha+o_j(1). (NPC9)

B^F is the drift variation of the ACTUAL stopped clipped field under
L_base+J. This is stronger than paying only the old base drift.

Since G is affine in F for each fixed bit, its proposal receiving value
satisfies

    P_t G_post
       =G+J(G_y-G)/M
       <=G+J|Delta W|/M.                                  (NPC10)

The weighted G product, NPC8--9 and the unweighted error in NPC4 imply

    sup_(t<=T) E[(1+N^tau_t/M) G_t]
                                  <= C_(T,R) alpha+o_j(1). (NPC11)

For the bounded square G^2, the proposal receiving term P_t G_post^2 is
again nonnegative. Its product identity therefore bounds the weighted
optional square by the terminal weighted G and weighted drift variation:

    E int (1+N^tau_(t-)/M) d[M^F]_t
                                  <= C_(T,R) alpha+o_j(1). (NPC12)

Equivalently, by compensation this pays the full actual velocity-jump
quadratic intensity, including the base and filtered channels. Every
exiting jump is retained. The standard localizations at fixed j,M justify
these identities; the bounds remove them in CPB's prescribed order.

The full count N after exit causes no difficulty for the frozen field.
Conditional compensation of its later proposals gives

    E[(N_t-N_(t cap tau_j))G_t/M]
       <=T E[G_(t cap tau_j)1_{tau_j<=t}].

Thus NPC11 also holds with the full N. Live work in NPC8--12 sees no
difference between the full and stopped counts. Replacing the stopped
field by a continued bounded phase estimator, when needed for a phase
observation, costs at most

    C_T sqrt[P(tau_j<=T)]

after Cauchy--Schwarz and NPC5. This is removed at fixed alpha,M,R before
taking a parameter diagonal. It is not silently suppressed.

## 4. A positive ordinary/recent mixture with uniform native work

For a fixed 0<h<=1 define the proposal shot weight

    L_h(t)=exp(-t/h)
           +(Mh)^(-1) sum_(0<S<=t) exp(-(t-S)/h),
    W_h(t)=1-h+h L_h(t).                                   (NPC13)

This uses the FULL proposal count, including null events. Both weights
are positive, E L_h(t)=E W_h(t)=1, and pathwise

    W_h(t)<=1+N_t/M.                                       (NPC14)

Therefore the weighted population Xi_h=W_h times the SAME actual path law
satisfies, uniformly in finite M>=1 and 0<h<=1,

    sup_t E[W_h G_t]
       +E int W_h(t-) d TV(B^F)_t
       +E int W_h(t-) d[M^F]_t
       +E int W_h[A_W+A_f+|TW|+|L_base W|+J|Delta W|]dt
                                  <= C_(T,R) alpha+o_j(1). (NPC15)

A shot changes W_h by 1/M. Thus the optional jump-square estimate also
holds with the postshot weight: its extra contribution is at most
M^(-1) E sum_proposals (Delta F)^2, paid by J|Delta W|.
This specifies the relevant jump-time convention.

NPC15 is weighted work for the actual underlying generator L_base+J.
The evolving weighted population has an additional source, written
explicitly next; NPC15 does not erase it or turn Xi_h into a new
source-free Markov law.

On an adequate Markov augmentation, let mu be the actual tagged law,
nu_h=L_h mu in the path-weight sense, and let P_t include the full
postproposal augmented state, including its updated count and exit record.
The exact balances are

    (partial_t-A_actual^*) nu_h=(P_t^*mu-nu_h)/h,
    (partial_t-A_actual^*) Xi_h=P_t^*mu-nu_h.                (NPC16)

Here Xi_h=(1-h)mu+h nu_h and h is constant in the experiment.
These identities follow directly from
dL_h=-L_h dt/h+dN/(Mh), using the postproposal test value.
The source P_t^*mu is a FIELD-FILTERED receiver, with its null mass.
It is not an instantaneous product law and is not equal to mu in phase.

## 5. What high-rate shot variance pays

HST applies without a likelihood because the full proposal intensity is
exactly M. Its variance is

    v_h(t)=E|L_h(t)-1|^2
          =(1-exp(-2t/h))/(2Mh).                           (NPC17)

After ANY common observation kernel, preserving I, the full tagged
nu_h and mu obey

    chi^2(nu_h|mu)<=v_h,
    ||nu_h-mu||_1<=sqrt(v_h),
    int |posterior(mu)-posterior(nu_h)|^2 dmu<=4v_h.         (NPC18)

These are observation comparisons between two descendant populations.
For Xi_h versus mu the corresponding chi-square and refit bounds
are h^2 v_h and 4h^2 v_h.

A source estimate additionally needs an observation unchanged at a
proposal. This includes spatial-only kernels, and kernels retaining
initial birth information that is also unchanged by proposals. For such
an observation K,

    K P_t^*mu=K mu.

The pure-cohort source in NPC16 then has Brier pairing bounded in absolute
value by sqrt(v_h)/h. The ordinary/recent mixture's source has pairing
bounded by sqrt(v_h). These bounds include their own observed posteriors,
using bounded Brier loss. The pure-cohort posterior refit divided by h
is at most 4v_h/h.

For example h=M^(-1/4) gives

    sup_(t,K) ||Knu_h-Kmu||_1 <= C M^(-3/8),
    int |spatial pure-cohort source pairing|dt
                                      <= C_T M^(-1/8),
    int spatial pure-cohort refit dt/h <= C_T M^(-1/2).      (NPC19)

NPC15 coexists with this high-rate diagonal without any exponential
likelihood cost.

For a ballistic observation X+tau V, a nonnull proposal changes the
observation to X+tau Y. Thus K P_t^*mu generally differs from K mu.
NPC18 remains true for the two descendant populations, but the ballistic
birth term K P_t^*mu-K mu is SEPARATE and is not paid by NPC17--19.
No all-observation source cancellation is claimed.

## 6. Weighted spatial fidelity and finite moments

For any beta>0 with 2beta<min(1,sigma), PFA's maximal moment bound and
NPC5 give

    sup_t E[(1+N_t/M)|V_t|^beta]<=C_(T,R,beta),              (NPC20)

by Cauchy--Schwarz using the velocity moment 2beta. The same estimate
holds with W_h and with a maximal-in-time velocity norm. It is uniform
in finite M and h. No first velocity moment is inferred when this beta
is below one.

The original genuine EVEN base receiver remains available:

    K_even(v,dy)=g_0(v)[r(y)+r(2v-y)]dy,
    J_0(v,dy)=g_0(v)r(y)dy,
    g_0(v) comparable to <v>^(-m),       m=d+sigma.

The pointwise even receiving identity used in PFA12 can be multiplied
by the predictable weight 1+N^tau/M. NPC9 pays the resulting centered
clipped curvature and NPC11 pays the incoming deficit. Thus, with
theta_r(t,x)=int r(y)f(t,x,y)dy,

    E int (1+N^tau/M) g_0(V_t)
                    |theta_r(t,X_t)-I|dt
                                  <= C_(T,R) alpha+o_j(1). (NPC21)

Truncating at |V|<=L and using NPC20 gives, after the continued-field
exit error has been removed,

    E int W_h |theta_r(t,X_t)-I|dt
       <=C_(T,R,beta)[L^m alpha+L^(-beta)].

Choosing L=alpha^(-1/(m+beta)) yields

    E int W_h |theta_r(t,X_t)-I|dt
       <=C_(T,R,beta) alpha^(beta/(m+beta))+o_j(1).          (NPC22)

The rate is sublinear. This note does not apply the natural Doob
endpoint cancellation to the enlarged generator, and does not import
CWF's linear spatial rate from another law.

## 7. Limits, scope and next obligation

The estimates first fix alpha, the finite M, the bounded receiver geometry,
and any h, then remove the classical, inner-cutoff and true-exit errors
in CPB's order. Their structural uniformity allows a subsequent finite
M=M(alpha) and h=h(alpha) diagonal. No infinite-rate common family is
constructed. All reset policies use the observed field, not the hidden tag.

The count normalization and the adaptive folded absorption are the new
ingredients here. CWF supplies the product-rule pattern and HST supplies
the shot variance and posterior refit. The present source remains the
filtered P_t^*mu in NPC16. In particular this does not prove that the
actual phase law has a uniformly broad conditional velocity distribution.

CAV's good-sender volume/covariance cap still has its interior, branch-gap
and curvature restrictions, and deteriorates with M. The filtered
channel can suppress velocity and spatial motion even with high rate;
no mixing conclusion follows from NPC15 or NPC19.

A closing argument must retain the full filtered receiver contribution
to the ballistic/current ledger, or prove a new invariant-observation
transport estimate. The original heterogeneous even-row sender and
the source-to-occupation interface are not resolved here.

## Exact evidence

- CPB: classical_prelimit_common_folded_transport_bridge.md,
  9c264371414cff9e6206dfe9c9abb6c36147c00d.
- PFA v2: pointwise_filtered_reset_acceleration_and_receiver_collapse.md,
  36da1038718b26d65ff5dad1977973196bf6fbf5; matching independent audit
  86d374c3cfbb9d0d9a2f898f46af47c1a2add81b.
- CAV v2: curvature_adapted_safe_resets_and_accepted_velocity_volume.md,
  6afb434009ce944069301ece1ae8c2814f8b583d. Its independent audit is separate.
- CWF: native_count_weighted_fold_and_uniform_mixture_fidelity.md,
  41e902b8db9f8a77f6255e2abbb16c97e4156c9e; independent audit
  c069203ce56402fc11bf375d545d49fe03fa2772.
- HST: high_rate_seeded_reset_total_variation_and_uniform_source_refit.md,
  4f6bd2a92baa18b9baa033985f7d40865440438a. HST3--15 give the exact
  variance, all-observation refit, and spatial-only source distinction.

Written and preserved through the functioning GitHub connector during
the local executor outage. No local numerical execution is claimed.
