# Small contrast forces a definite killing debit for separated colours

Date: 22 November 2026. Author: `/root/original_communication`.
Identifier: **SGC35**.
Status: **proved Gaussian weak-law lemma and alternative small-contrast
closure; independent audit requested**.

The terminal-time observation in Section 4 of SGF35 closes once one
retains one actual physical population and its fixed-classical-stage
separation. The terminal covariance may then go to zero before the
native limit. This gives an alternative verification of the repository's
ALREADY KNOWN small-contrast theorem. It does not enlarge that coefficient
class or resolve unrestricted contrast.

The native fine-face observation and its application to COL35 were
suggested by `/root/proof_challenge`. The proof below spells out the
weak-law chain, exact terminal-time average, and residual-amplitude
scaling. It does not require a uniform choice of the implementation mesh.

## 1. A weak population lemma

Fix 0<T_1<T_2<T_3, a velocity-jump order 0<sigma<2, and d>=1.
For i=0,1 let mu_i(t) be finite nonnegative phase measures on
R^(2d), with total mass at most M. They have a common compact phase
support for almost every t in [0,T_3]; this compact set may depend on
the particular experiment. Suppose their distributional weak equations
on the full strip are

    partial_t mu_i+div_x(v mu_i)
                       =(L_(q_i))^*mu_i-kappa_i.     (C1)

The nonnegative true-or-declared killing measures kappa_i are finite.
There are no unrecorded births or boundary terms in (0,T_3). A signed
source can instead be included with its total variation in the debit.
Every row is source-even and obeys

    c_*<=q_i(t,z,w)=q_i(t,z,-w)<=Lambda_* .           (C2)

The two rows MAY differ, and may retain latent histories before their
weak-law projection. SGF's original source-square formula includes the
bit and every latent index; it needs the common constant lower floor,
not equality of the two residual rows.

Assume their initial measures each put mass at least m_*>0 in a fixed
phase ball B_R. Finally assume there is a number delta>0 such that,
for almost every t,

    dist(supp mu_0(t),supp mu_1(t))>=delta.           (C3)

The distance is Euclidean phase distance. Its positive value may
depend arbitrarily badly on the experiment. It need not be uniform in
a later sequence of experiments.

There is a contrast threshold epsilon_*(d,sigma)>0 such that if

    (Lambda_*-c_*)/c_*<=epsilon_*,                   (C4)

then

    ||kappa_0+kappa_1||_[0,T_2]>=b_*>0,              (C5)

where b_* depends on d,sigma,c_*,Lambda_*,T_1,T_2,R,m_*,M, but NOT on
delta or the size of the experiment-dependent support compact set.
The same statement holds with the sum of actual signed-source
variations added to the left side.

## 2. Gaussian observation of the same weak population

Set free coordinates y=(x-tv,v). At physical time t, a velocity jump w
has map J_t w=(-tw,w). For each T in [T_1,T_2] use exactly SGF35's
backward covariance

    a_0=(2-sigma)/sigma,
    Gamma_T(t)=2theta int_t^T (T-u)^(a_0)J_u J_u^Tdu,
                                                       0<=t<T. (C6)

The positive theta is chosen by SGF S7 for a fixed mark cutoff delta_m.
Here delta_m is not the support separation delta in C3. Let u_i be
the Gaussian convolution of the free-coordinate mu_i(t), u=u_0+u_1,
p=u_1/u, and

    B_T(t)=int u p(1-p).

SGF35, exact **144ecb4610425a0fbb61dff2f32cc7a01dec2863**, independently
audited at **0e44cf6d3d957e174705eb826e3dc5e178808239**, gives

    d B_T(t)>=-gamma B_T(t)/(T-t)dt-dD(t),            (C7)

where D is the physical-time marginal of kappa_0+kappa_1 (and the
declared signed-source variation, if present). The SAME D is used for
every terminal parameter T. Under C4 choose delta_m so that gamma<1/2.
Only gamma<1 is needed below.

For completeness, C7 is valid at the present weak-law level. On any
closed band 0<=t<=T-epsilon, Gaussian convolution gives smooth phase
densities. Compact source support bounds their posterior derivatives
of each fixed order on that band: posterior derivatives are finite
conditional moments of the bounded source centres multiplied by fixed
inverse covariance matrices. The Gaussian Brier first variations are

    d[u_0u_1/(u_0+u_1)]/du_0=p^2,
    d[u_0u_1/(u_0+u_1)]/du_1=(1-p)^2,

both in [0,1]. Finite symmetric mark annuli and smooth time
regularization therefore justify the ordinary chain rule first.
The small-mark second-order bound, full outer-tail mass, and the signed
Gaussian fourth-order estimate used in SGF permit the annuli to exhaust
all marks. The bounded first variations bound every true killing or
signed-source term by its literal mass. Thus the distributional
inequality C7 survives. No density of the unobserved source measure,
no adjoint regularity, and no source-row continuity have been used.

Equivalently one can regularize the Brier denominator, use compact
observation cutoffs, and then remove them by the same Gaussian moment
bounds. The initial measures are retained as the actual t=0 trace of
C1. A possible loss exactly at t=0 is included in D. The completion
time T_3 lies beyond every terminal parameter in the average, so its
mass is not mistakenly charged as an interior source.

## 3. The fine face at a fixed classical stage

The free-coordinate map and its inverse have uniformly bounded norms
for t in [0,T_2]. Thus C3 gives a free-coordinate separation at least
c_(T_2)delta. Also

    ||Gamma_T(t)||<=C theta (T-t)^(2/sigma)           (C8)

uniformly on this terminal rectangle. Decode a Gaussian observation by
the nearer of the two closed source supports. A mistake requires its
Gaussian noise to have norm at least c delta/2. The optimal Brier risk
is at most the resulting binary error, hence

    B_T(t)<=C_d M exp[-c delta^2/(theta(T-t)^(2/sigma))] (C9)

for all sufficiently late times for which C3 holds. In particular

    (T-t)^(-gamma)B_T(t)->0                          (C10)

as t approaches T through the full-measure set of such times. The
value of delta is fixed in this passage. No uniform lower bound for
delta across a native approximation is necessary.

Multiply C7 by (T/(T-t))^gamma and pass to the fine face using C10.
For almost every T (enough for the next integration), this gives

    B_T(0)<=int_[0,T) (T/(T-t))^gamma dD(t).          (C11)

Atoms of D at individual terminal parameters are harmless for the
terminal-time average. This limit uses the same weak population and
the same D at every T; it is not a family of differently stopped laws.

## 4. Coarse overlap and integrable true-removal weight

The initial measures each have mass m_* in B_R. The covariances
Gamma_T(0), T in [T_1,T_2], form a compact family of strictly positive
matrices. On one fixed observation ball their Gaussian densities from
all source points in B_R therefore have a common positive lower bound.
Since the Brier perspective a b/(a+b) is increasing in each argument,
this proves

    B_T(0)>=b_0>0,                 T_1<=T<=T_2,      (C12)

with b_0 depending only on the parameters stated in Section 1.
Mass outside B_R cannot reduce this lower bound.

Integrate C11 over T in [T_1,T_2]. Nonnegative Fubini and gamma<1 give

    b_0(T_2-T_1)
       <=T_2^gamma int dD(t)
             int_max(T_1,t)^T_2 (T-t)^(-gamma)dT
       <=[T_2/(1-gamma)] D([0,T_2]).                 (C13)

This proves C5. The threshold gamma<1 is exactly where the literal
same-law time average pays the true removal measure. No small-power
factor was attached to a removed particle.

## 5. Native application with residual amplitude kept small

Here is the interface with the complete ZBU32 failure fields and the
audited IPB35 construction; it supplies an alternative proof of a
known proper class. The authoritative target and its native sharp
failure reduction are unchanged.

Suppose the original rows lie in [lambda,(1+epsilon_0)lambda], with a
fixed sufficiently small epsilon_0>0. In IPB choose

    c=(1-epsilon_0)lambda,
    eta0=epsilon_0 lambda/2,
    M=4epsilon_0 lambda.                             (C14)

The strict residual inequalities required by IPB hold:
eta0<lambda-c and M>Lambda-c. The residual constant rows b_I therefore
have the form epsilon_0 lambda times even rows in [1/2,4]. The proof
of COL35's resolvent estimate, exact
**2fe65b2d223cddbe7a7cf99210bc10fcca835cdc**, scales exactly to

    R_h^I(w)<=C_(d,sigma)epsilon_0 lambda h nu(w).     (C15)

Indeed R_h for the row epsilon_0 lambda times b_tilde is R_(epsilon_0
lambda h) for b_tilde; its structural contrast is the fixed number 8.
Thus each own-height population, collapsed separately by COL35, has
an even effective row

    c<=q_(eff,i)<=c+C_(d,sigma)epsilon_0 lambda.      (C16)

The common native classifier is not needed to identify the two rows
with each other. The lemma permits different rows satisfying C16.
Choosing epsilon_0 small enough makes their common interval satisfy C4.

Use the complete original ZBU heights F0,F1, with

    F0+F1>=d_sep/alpha,
    F_i(initial_i)=o_j(1),
    original source bound C0+o_j(1).

Their exact source is
`../../2026-11-19-morning-continuation/notes/native_zero_birth_union_source_budget.md`,
**13364903477669cc33c67f721b252a011b191c57**. Both exact anchors are at
calendar time zero and in a fixed compact phase set. Fix a common
physical horizon T_3> T_2> T_1>0 inside its legal strip. Stop each
own-height IPB law at F_i>=d_sep/(4alpha), at a large genuine phase-box
exit, or at T_3. The audited unscaled full-terminal height ledger gives

    P(height-threshold exit)<=C_(epsilon_0)alpha+o_j(1). (C17)

A source box of radius R_alpha growing sufficiently fast makes its
additional exit probability O(alpha). This uses the ordinary stable
maximal bound for the actual upper-bounded rows and the expected total
clock bound; the source box and then the classical stage are chosen
before the implementation mesh. No height estimate is used to charge
a geometric source exit. True full receivers are kept in both ledgers.

For each fixed alpha choose the classical stage large and then the
Poisson mean h small enough that the IPB splitting defects are O(alpha).
The positive interior terminal measure in COL13 is kappa_p plus the
full virtual auxiliary endpoint measure kappa_a_tilde. Its mass equals
the actual termination probability, so

    D([0,T_2])<=C_(epsilon_0)alpha.                   (C18)

The virtual receiver is used only in this bounded weak-law identity;
the unscaled height estimate in C17 continues to use the actual true
receiver. There is no replacement of that receiver's height by its
virtual continuation value.

For this fixed classical stage and finite source box, the two live
supports are uniformly separated. To check it, take a single smooth
cutoff X=psi(alpha F0) that is zero for alpha F0<=d_sep/4 and one for
alpha F0>=3d_sep/4. On the first own-height live law X=0; on the
second, F0>=d_sep/alpha-F1>3d_sep/(4alpha), so X=1. On the compact
phase-time source box, continuity of this SAME X gives a positive
uniform separation delta_(alpha,j)>0 between those two closed level
sets. There is no assertion that this separation is uniform in alpha,
j, or h. The proof of Sections 2--4 does not need such an assertion.

Apply C5 to these very physical populations. Their entrance mass and
compact anchors give one b_*>0 independent of alpha,j,h. C18 then
contradicts C5 as alpha decreases to zero. This rules out the native
failure sequence for the stated sufficiently small original contrast;
the already audited sharp-failure/time-bridge reduction returns the
complete authoritative Holder conclusion in that proper class.

## 6. Scope and ancestry

The repository already proves the full target at sufficiently small
contrast. Its original theorem and audits are cited and reconciled in
`../../2026-10-28-continuation/coupling_small_contrast_exact_holder.md`,
exact **0f53e5ae1f3c7eb9cde60b778873d485fc5065d1**, which was read
completely before this note. That earlier compactness proof identifies
a constant limiting generator. The present proof instead uses the
fixed-contrast signed Gaussian current, the exact physical residual
collapse, and a same-law terminal-time average. No improved contrast
threshold, exponent, or new coefficient class is asserted.

For unrestricted contrast SGF's gamma need not be below one. The
literal average in C13 then need not exist, and C17--18 alone do not
repair it. The result does not justify discarding true removals,
replacing them by a small entropy-power debit, or choosing a universal
implementation mesh from the unscaled height/source bounds.
