# Independent audit of unregularized binary entropy current transfer

Date: 2026-11-16 UTC. Auditor: /root/native_information.
Verdict: **NO_GAP_FOUND at the stated same-law, after-birth, complete-current scope.**

## Frozen source and inspected inputs

Candidate: NET26 version 1,
notes/root_unregularized_binary_entropy_current_transfer.md,
Git blob e2a6dafda306a8d224565d8c3f4109178512939b.

I read the complete frozen file and reconstructed the bounded-weight
entropy continuity, original-mass full-tail estimate, perspective
identity, endpoint regularization, native martingale payment and
negative-norm conclusion. The review binds this exact version.

Supporting material read at the actual use points:

- BWT v1, 3c8efae762f1364800c55472b0080414348be039, complete:
  one original endpoint-grounded posterior, full physical tails,
  finite cohort mass, after-birth strip, native fidelity and the
  precise weak norm.
- JET v1, e589ce2c243e2e7949ea9ba8f6a1624530b08c91, complete:
  full perspective chain with fixed positive spatial blur and
  its restriction to fixed smooth entropies.
- NLA v2, a0b78dd9cf86ae5c47327a3028c7754b878fd8e9, Sections 1--5
  and the exact NLA16--18 source/energy passage: actual normalized
  first-product cohort, complete ground prefix, one future reward,
  and harmonicity before that reward.
- BPE v1, 1ac81b413e41d63945a4085f73d8ab642060fa73, read completely:
  inherited coordinate entropy budgets and the explicit distinction
  between physical entropy and a posterior-prior refit. NET's
  scalar martingale payment is reconstructed below, not imported
  from BPE's different two-upper-cost field.

This verdict does not certify an entropy source trace inside an external
birth strip, a joint beta-logarithmic entropy, or a separated transport
carrier. Those are explicitly outside NET's theorem.

## 1. Bounded-weight entropy continuity has no endpoint floor

For 0<=w<=L on the same probability space, write
m=Ew, a=E(wA), a'=E(wB), u=EA, v=EB and e=E|A-B|. The weighted
Bregman expression is

    E[w phi(A)]-a log u-(m-a)log(1-u).

The first term's difference is bounded by C L omega(e), using the
binary entropy modulus and Jensen for the concave function omega.

For the cross entropy, a<=Lu, a'<=Lv and |a-a'|<=Le.
If min(u,v)<=e, then both means are at most 2e. For small e,
r|log r| on [0,2e] is bounded by C e[2+log(1/e)].
If e is bounded below, the boundedness of
r|log r| supplies the same estimate after changing C.

If min(u,v)>e, the two means have ratio at most two and

    |(a-a')log u|<=Le log(1/e),
    a'|log u-log v|<=2Le.

The complementary cross entropy is identical after replacing
(u,v,a,a') by (1-u,1-v,m-a,m-a'). Zero means are harmless:
the corresponding weighted color mass is also zero.
Splitting a signed w into its positive and negative parts proves
NET2 for |w|<=L. The same weight is retained for both A and B.

For the observed finite measure of mass m_J=int_J int p,
normalization gives exactly

    int p omega(e(t,y))<=m_J omega(delta/m_J)
                       =delta[2+log(m_J/delta)]

when m_J>0. Replacing m_J by its structural upper bound yields
NET4. There is no division by an uncontrolled small color or birth
fiber mass. If m_J=0, all terms vanish.

## 2. The entropy tail is controlled by ORIGINAL mass

The new full-tail argument is valid even though Bernoulli relative
entropy is unbounded pointwise. Given the field A, add a uniform
variable to form B with P(B=1|A,all original variables)=A.
At each fixed output, its weighted mean is still u. Since phi(A)<=0,

    d(A|u)<=-A log u-(1-A)log(1-u).

The right side is the conditional expectation of the corresponding
Bernoulli cross entropy of B. This enlargement is only an algebraic
tail estimate; it does not replace the actual immutable tag or law.

Let p0_i be the ORIGINAL convolved mass of B=i and p_i its
ground-weighted mass. With g=G<v>^(-1-sigma),

    t_i=p_i/(G p0_i) in (0,1] when p0_i>0.

The positivity of g means zero weighted color mass cannot hide a
positive original color mass. Since p<=G p0,

    log(p/p_i)<=log(p0/p0_i)+log(1/t_i).

For the corresponding tail-weighted mass a_i, the pointwise estimates

    |v|<v>^(-1-sigma)<=R^(-sigma) on |v|>R,
    |v|<v>^(-1-sigma)<=
                         (<v>^(-1-sigma))^[sigma/(1+sigma)]

and conditional Jensen for the concave power gamma=sigma/(1+sigma)
give

    a_i<=C p0_i min(R^(-sigma),t_i^gamma).

The first logarithm therefore sums to at most
C R^(-sigma)p0 log 2. For the second, put r=R^(-sigma).
On t>=R^(-1-sigma), log(1/t)<=(1+sigma)log R.
On the complementary interval, set z=t^gamma<=r and use
z log(1/z)<=C r[1+log(1/r)]. This proves NET8 for all R>=2,
with constants allowed to depend on sigma.

Summing the two colors and integrating the output returns only
the original finite cohort mass and strip length. Thus NET5 is
uniform in spatial blur, the field A, its endpoint proximity,
and the spatial prior. It neither assumes an original first
velocity moment nor discards any physical tail.

Applying NET2 on |V|<=R with the SAME signed weight V and paying
both tails separately gives NET9. R=delta^(-1/(1+sigma)) yields
NET10 for small delta; delta=0 follows by first fixing R and then
sending R to infinity.

## 3. The perspective identity has the claimed sign and terms

Write c_0=E[k g V_g], c_A=E[k g V_g A], and j=E[k g V].
The weighted moments satisfy

    partial_t p+partial_y j=c_0,
    partial_t(pu_A)+partial_y(j u_A+J_A)=c_A.

For a smooth scalar phi, their perspective chain is

    partial_t[p phi(u_A)]
      +partial_y[j phi(u_A)+J_A phi'(u_A)]
      =phi'(u_A)c_A+[phi(u_A)-u_A phi'(u_A)]c_0
                                  +J_A phi''(u_A)u_(A,y).

The live entropy moment has source
E[k g{B_g phi(A)+V_g phi(A)}], because A is harmonic or immutable.
Subtracting the displayed perspective identity gives exactly NET12:

    partial_t D_A+partial_y F_A+T_A
      =E[k g B_g phi(A)]+E[k g V_g d(A|u_A)].

The centered flux is E[k g V d(A|u_A)], including its linear
Bregman term. The sign of T_A on the left is correct.
The canonical natural drift is already part of harmonicity;
its chain rule contributes no extra jump Bregman source.
There is no continuous velocity martingale contribution in this
pure-jump setup, and the fixed observation scale creates no
additional copy generator.

## 4. Unregularized chain passage is controlled

For phi_tau(a)=phi(tau+(1-2tau)a), its Bregman divergence is
the Bernoulli relative entropy after applying the SAME binary
symmetric channel to both arguments. Log-sum/data processing gives

    0<=d_phi_tau(a|u)<=d(a|u),

with convergence as tau decreases to zero. Monotonicity in tau
is not required for the proof; domination suffices.

This comparison controls every limiting term:

- The entropy defects are bounded by their unregularized conditional
  Bregman expectations, which are at most p log 2.
- The potential terms are bounded by C times those defects.
- On |V|<=2 the flux is bounded by 2p log 2 after posterior
  integration; on the complete complement NET5 gives integrability.
- The full jump sources are dominated by NET1's finite entropy work.

Consequently dominated convergence passes the tested identities.
For the native application the entropy work's finiteness is proved
by Section 5 below, so it is not an additional unverified native
hypothesis.

At each fixed epsilon, the convolved moments are continuous in time
and smooth in output at the fixed classical stage. Positive total
U and 1-U masses, or the corresponding two immutable color masses,
and positivity of the Gaussian give 0<u_A<1. On compact time-output
sets these means are bounded away from the endpoints. Hence
J_A phi_tau''(u_A)u_(A,y) converges locally to NET11.
A wholly degenerate constant mean is consistently represented by
the same tested regularization. No global pointwise bound on the
unregularized posterior score is asserted.

## 5. The native entropy-work payment uses the exact first cohort

Under NLA's conservative natural law, U_t is a bounded martingale
through the pre-reward interval. The smooth convex chain gives

    E phi_tau(U_T)-E phi_tau(U_S)
                       =E int_S^T B_g phi_tau(U)dt.

The terminal value phi_tau is nonpositive. Localization is legal
at each fixed tau by the full quadratic bracket; removal uses
bounded martingale integrability. Fatou on the nonnegative jump
terms and convergence of the bounded initial entropy yield

    E int_S^T B_g phi(U)dt<=E h(U_S).

Because I is binary, h(U_S)=h(|U_S-I|). Concavity gives
E h(U_S)<=h(E|U_S-I|), bounded by C d log(e^2/d) for small d.
NLA16--17 give this aggregate initial fidelity for the SAME
fixed-future reward on its actual normalized first-product cohort.

No uniform small-error assertion is needed on each separately
normalized birth-time or color fiber. Apply the martingale identity
on the retained aggregate cohort and Jensen after integrating its
actual birth coordinate. Its one fixed positive total normalization
only changes a structural constant.

The exact prefix identity is

    dQ^g/dP|F_t=(g(V_t)/a0) exp[-int_S^t V_g].

Since V_g is uniformly bounded on the fixed horizon, original
endpoint-weighted NONNEGATIVE work and its natural expectation
are comparable. This gives NET16 and the corresponding ordinary
fidelity bound delta<=C d_j. No derivative norm or change of future
law enters that transfer.

## 6. Uniform negative norm and remaining scope

NET2 controls the defect difference and the bounded V_g-weighted
potential difference. NET10 controls the whole physical flux
difference. The remaining source difference is the nonnegative
full entropy work E_ent. Testing their exact identity against
NET's fixed C1 test class proves NET13, uniformly in every
positive epsilon. NET16 then gives NET17.

For a spatially readable immutable bit, the ordinary conditional
binary entropy tends to zero as blur is removed, by bounded
continuous approximation (or the already established vanishing
Brier-risk argument followed by the binary entropy modulus).
At fixed R its compact velocity flux is at most R times that
entropy. NET5 uniformly removes the tail afterward. Thus the
COMPLETE signed current tends to zero in the claimed negative
norm.

This does not control its absolute variation, a separate mixed
carrier, an epsilon-dependent multiplier with growing derivatives,
a moving-blur equation, or the source/ordinary posterior trace
inside a new external birth strip. The final source warning is
essential: NET2 compares conditional expressions under ONE
ordinary posterior and does not by itself compare an incoming
source posterior to it.

No material gap was found in the frozen candidate's stated theorem.
