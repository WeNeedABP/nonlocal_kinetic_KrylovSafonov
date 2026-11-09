# Audit of the Student scale gap and critical-source absorption

Date: 2026-11-09 UTC. Reviewer: /root/scalar_endpoint.

Candidate: ../notes/student_scale_gap_and_critical_source_absorption.md,
frozen blob ce0b988bc4a8610a0a142d56f734527449d4c254.

Verdict: **NO_GAP_FOUND in the stated exact-observation and finite-floor
ledger scope.** The final native conclusion is explicitly conditional on
an actual critical terminal law, measurable diagonal family, and native
moving-face estimates. This audit is not a proof of the original current
or spatial covariance bound.

Independence disclosure: before the candidate was frozen, the author sent
the parameter-gap identity and asked about source/scale signs. I checked
those signs and the post-observation source layer in a brief message.
The review below reconstructs the complete frozen note, including the
normalization, coarse interval, and native endpoint obligations. I also
authored the separate CSP construction of the terminal law; that input
therefore requires its own independent review.

## 1. Observation identity for arbitrary input measures

Condition on the input Z. Let b_0=E[I|Z] and let B_H be the posterior after
the independent Student channel. Conditional orthogonality gives

    E(I-B_H)^2 = E(I-b_0)^2 + E(b_0-B_H)^2.

This proves SIG1 for any probability input and binary tag. No input
density, first moment, or semigroup ordering of Student scales is used.

For a positive H, differentiate the variational squared-error functional
at its posterior minimizer. The output derivative term vanishes because

    E[(I-B_H) a(O)] = 0

for every bounded output function a. In the remaining kernel derivative,
the cross term between I-b_0 and b_0-B_H vanishes conditional on the
input and its independent noise. The (I-b_0)^2 term integrates to zero
because int partial_H p_H=0. The remaining term is exactly SIG2.

The explicit score is

    H partial_H log p_H
      =-d+(d+sigma+2)|w|^2/(H^2+|w|^2),

with range [-d,sigma+2]. Consequently the absolute value of SIG2 is
bounded by max(d,sigma+2)Delta_H/H, as claimed. For singular spatial
marginals one disintegrates over the unchanged spatial coordinate;
all density arguments then use the common spatial marginal times
Lebesgue measure in the smoothed velocity. On a compact positive
H interval the relative derivative bounds control the density and
posterior derivatives, so the differentiation is legitimate.

The conclusion is an absolute derivative estimate. No monotonicity of
information under an arbitrary change of Student scale is inferred.

## 2. Both source layers use the same actual birth

At the zeroth level the true source G_0 has the same tagged masses as
rho_0, because its actual incoming rate f is deterministic and
tag-independent. The perspective derivative therefore equals

    omega f[r_0-Err_(G_0)(b_0)].

Common convolution takes that same source to G_1=G_0*p_H and the
incoming population to rho_1. Thus the analogous identity is valid
at level one with r_1 and b_1. This is an observation of the original
physical source; no extra physical jump or descendant smoothing is
inserted.

The componentwise comparison G_j >= (1-delta)rho_(j+1) implies

    Risk(G_j) >= (1-delta) r_(j+1),

by the variational characterization of risk. Expanding prediction
error around the posterior of G_j gives

    Err_(G_j)(b_j)=Risk(G_j)+R_j.

Substitution yields exactly SIG6 for j=0,1. In particular its second
coercive difference is r_2-r_1, and not a duplicate of r_1-r_0.
All true receiving refits are present.

## 3. Sign of the changing-scale term and the complete ledger

For fixed H, STP supplies

    D E(rho_1)=T_k^1+S_1+W_1.

When H=H(tau), D H=-H'. Since E(rho_1)=tag mass-r_1, the additional
chain-rule term is +H' partial_H r_1. This is the sign in SIG7.
It is not a derivative of the earlier physical protocol; D keeps
L=t+tau fixed and differentiates the actual physical evolution on
that diagonal.

Multiplying the first observation level by c and adding gives the
source/scale upper bound

    omega kappa(r_0+c r_1)
      -[omega(f-kappa)-c C_score|H'|/H]Delta_0
      -c omega(f-kappa)Delta_1
      -omega f(R_0+cR_1),

which matches SIG9. The source convention is consistent:
T_k+S=T_q, so there is no double counting of the added source.

For H^sigma=beta tau one has |H'|/H=1/(sigma tau). The lower bound
omega(f-kappa)>=omega_0 c_*/(2 beta tau), together with SIG12,
indeed implies that the scale term uses at most half the first gap.
The remaining half gap, full second gap, and both refits are
nonnegative and have the stated critical rate.

## 4. Finite positive debit, including the coarse interval

The fine positive cost is proportional to

    int_0^(tau_*) [tau log(e/tau)^a]^(-1)d tau,

which is finite precisely in the displayed regime a>1. Its constants
retain beta^(-1). The row interval remains fixed because the SCS
subchannel and contraction bounds are scale invariant.

For completeness, the normalized coarse-scale cost is also finite
without an eta-dependent loss. The elementary inequality

    Delta_0=r_1-r_0 <= r_1 <= r_*/c

gives

    c C_score |H'| Delta_0/[H(r_*+eta)]
                        <= C_score |H'|/H.

Thus any locally absolutely continuous positive H with finite
int |H'|/H on the fixed coarse interval pays that term by a fixed
constant. Merely using Delta_0<=1/4 before normalization would not
give this uniform statement; the stronger displayed inequality is
already a consequence of the candidate's definitions and completes
the claimed coarse-cost justification.

## 5. Diagonal normalization and native faces

Along t=L-tau,

    d_tau r_* = D E_*.

Dividing SIG9 by r_*+eta and integrating gives SIG14 with the shown
direction of inequality: the logarithmic coarse/fine difference is
a lower bound for the remaining current after the positive source
cost is removed, and the coercive terms move to its lower-bound side.
The source cost is at most int omega kappa because
r_*/(r_*+eta)<=1.

The candidate retains the true physical times of the coarse and fine
faces. Its terminal assertion is conditional on an actual law, not
on the unavailable terminal L2 likelihood. Under those stated inputs,
both the joint copy and the additional Student noise tend to zero
for each fixed alpha. Continuity of the original clipped field,
the actual terminal path, and bounded prediction error pass the
fine risk to O(alpha). The coarse risk has the old fixed-copy positive
floor. Jensen's inequality then gives theta log(1/alpha)-C with
eta=alpha^theta, 0<theta<1, after averaging the actual moving strips.

Every use of the current identity is first at positive copy floor.
The candidate does not silently assume absolute integrability of
the original current at zero, and it does not discard physical-time
faces in a rectangular rewrite.

## 6. Exact surviving limitation

SIG proves that the changing Student scale can be paid by the true
source gap at a critical source rate. It leaves T_k^0 and the signed
spatial term W_1 in the combined current. Neither instantaneous
source comparability, the scale derivative estimate, nor the second
receiving refit automatically bounds these terms. No target-closing
claim or positive-age regularity is present in the reviewed note.

