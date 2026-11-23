# Independent audit of the corrected observable and remaining mixed current

Date: 23 November 2026. Reviewer: `/root/proof_frontier`.
Candidate: WCC37,
`../notes/root_corrected_observable_exact_remaining_cross.md`, complete
frozen Git blob **97b63f226644c8345cb40d8c5faf57ad77f0820f**.

**Verdict: NO_GAP_FOUND in the stated finite-stage complete lower-current
reduction and its coarse/fine interfaces.** This is a written independent
reconstruction, not formal verification. The mixed receiving term W13 is
not controlled by this audit, and no native propagation theorem follows.

## 1. Complete sources inspected

I read the entire candidate. I reread the full NFR35 source
`458d6c63c06528355ea2416674d9b95c0b6781ea` and its exact audit
`dced7109b138086682bf3147b731bcb1a5807614` against the new weighted-kernel
use. The full ACK, RTO, cap/source and GSC inputs were read in this window.
USP at `066544f4eded3babe505acc900ebde741d4d5edb` was independently
reconstructed in audit `b8c49ba7be0d5e64522b74b7d201182e1478298c`.
CPC at `8ca4704a3cc448a36695251a4299af281a84eb4e` was independently
reconstructed in audit `1845b1ebd49f7dde488a9f4fa95615109420a042`.
The complete PMI source `68cb258ad218967e85a6f72472db5ad08a960540`
and its matching audit were also read.

The physical law is one unchanged source-feasible actual law. The new
kernel is universal over the stated q0 interval and independent of the
realized physical history. No new-functional raw optimizer is assumed.
These distinctions are used, rather than merely listed, in the proof.

## 2. Source derivative and the effective gray coefficient

Differentiating the feature arrays, the cap baseline and the gray term
gives exactly

    b_i=-beta_h[g_i phi_i^k-m_N sqrt(g_0g_1)+R g_i].

Because phi_i^k>=0, m_N<=1 and sqrt(g_j/g_i)<=exp(B/2), R>=exp(B/2)
makes this derivative nonpositive. Multiplication by the actual source
inequality A_q h_i<=-eta-delta J_i therefore gives W8 with the favorable
sign. The subtracted height action uses the SAME q as the actual law.

At each fixed time and covariance, the kernel mass is source-independent.
Writing F as the k_N integral of L_(R/m_N) is exact because the prior has
mass one. Dividing by m_N gives a probability convolution and gray
coefficient R/m_N>=R. NFR's loss factor is decreasing in that coefficient,
so the uniform loss epsilon_R is valid without a deterministic lower
bound on m_N.

This is a fixed-time physical comparison. Differentiating R/m_N as though
it were an additional physical source would be incorrect. In the genuine
time/kernel derivative, the gray term is kept unweighted and independent
of k; the candidate instead uses its exact L0 kernel variation.

## 3. Reconstructing the physical reserve in W9

At each finite receiving mark, write the source-completed collision as
the joint height/decision Bregman plus its linear decision increment.
NFR bounds the former below by (1-epsilon_R)D_theta. Thus, for an
arbitrary actual row q<=b,

    C_q >= J_frozen(q;k_N)-epsilon_R b P_k.

The loss estimate uses D_theta>=0. The unit-row source integral of
D_theta is P_k because the old-decision Euler identity cancels its linear
part. This cancellation holds for the common positive convolution k_N;
it does not require Gaussian shape.

Decomposing q=q0+a/4 gives

    J_frozen(q;k_N)=J_frozen(q0;k_N)+(a/4)P_k.

Hence epsilon_R b<=a/8 proves W9. The source contribution S_N is
additional and nonnegative. The row q0 has lower bound 3a/4, exactly
the row interval used in CPC and the universal potential.

Changing the output variable after a physical mark, and then using
evenness, represents J_frozen(q0;k_N) by L_(q0,z)k_N paired against
the source's L0. The coefficient remains frozen at the actual sender z;
no receiving coefficient or posterior row has been substituted.

## 4. Kernel variation and the literal old-decision copy

The variational identity W6 follows from minimizing separately at each
output. Its loss is nonnegative. For any new positive kernel k_b, testing
the new infimum with the old minimizer gives W10 with the stated upper
sign. This is a concavity trial, not an equality of a finite difference
with one Euler derivative.

The derivative of m_N U is already included in L0. Omitting it would
leave an incorrect order-one copy baseline. The gray penalty is independent
of the observer, so it has no boundary-copy variation.

USP's strict-future definition makes the potential unchanged by insertion
of a mark exactly at the current boundary. Consequently the true new
kernel is w_N times the newly broadened Gaussian, not convolution of the
whole old k_N. Independent-boundary removal has the opposite sign to
addition. W10 therefore gives the LOWER bound used in W11.

Between boundary removals in the free chart, the own-time covariance is
fixed. The separate explicit time derivative is K partial_t w. This is
the convention in W11; differentiating the Gaussian again would double
count the copy. The actual law and source fields are independent of the
observer realization, which is needed to average these physical currents.

## 5. The complete product calculation

For w=exp(-gamma P), the full chain rule gives

    (partial_t+L_q0)w
      >=gamma V_N w+int q0 w[exp(-gamma Delta P)-1
                                             +gamma Delta P]nu.

The bracket is the nonnegative convex remainder. The exact product is

    (partial_t+L_q0)(Kw)-w B_copy K
      =w(L_q0 K-B_copy K)+K(partial_t+L_q0)w+Gamma_q0(K,w).

CPC bounds the first term below by -V_N K w. Combining all terms yields
W12 with coefficient gamma-1 and with the entire mixed expression W13
still present. There is no missing copy or height-source term in this
finite-stage lower bound.

At one mark, setting r_K=K'/K and u=-gamma Delta P gives exactly

    [K B_q0(w)+Gamma_q0(K,w)]/(K w)
       =r_K(exp(u)-1)-u.

This checks W14 and its sign conventions. The integrand is compensated
at small marks; its linear pieces cannot be integrated separately for
sigma>=1. Its unrestricted scalar minimum is 1-r_K+log r_K. The Gaussian
logarithm has a divergent quadratic full stable tail, so the candidate
correctly does not use that minimum as a full-tail bound.

## 6. Coarse/fine values and regularization scope

Since exp(-gamma B_N)K<=k_N<=K, the nonnegative variational loss proves
both inequalities in W7 before taking any expectation. The upper bound
therefore retains the original negative fine strip with the same unweighted
gray penalty. The potential vanishes at and after its declared age cutoff.

For the coarse entrance, intersect the fixed positive-probability Gaussian
event with B_N<=M. A uniform moment bound makes the discarded probability
smaller than half the original event, without independence. The surviving
gap is bounded below by a fixed factor exp(-gamma M); the native gray
and buffer penalty tends to zero when R/H does. This gives the claimed
coarse interface with constants allowed to depend on the fixed gamma.

The current statement is at the declared classical stage and positive
age cutoff. A covariance floor used during finite observer truncation must
preserve the scalar-block future geometry needed for CPC/USP; one can use
two positive isotropic variance masses at distinct times beyond the finite
work band, then remove that floor in the declared order. No uniform
inverse-moment claim for an empty truncated observer is implicit here.

At fixed positive age, the explicit potential's derivative bounds and
Gaussian translation bounds give the required full small-mark and tail
integrability. Signed terms require these bounds during passage; Fatou
alone applies only to the displayed nonnegative reserves. The candidate
does not assert an unaudited age-zero differentiated identity.

## 7. The surviving positive-estimate problem

W13 is weighted by L0, which is generally of order one and is an output
decision loss. ACP/PMI's small actual phase-field energy applies only when
a literal xi increment appears. None has been produced in W13 merely by
writing W14. The remaining task is to use decision adaptation, the source
reserve, or a valid centered-loss identity to control that expression.

The normalized-kernel mass obstruction does not contradict this reduction:
W12 claims no universal nonnegative kernel operator and retains a signed
mixed term. This audit confirms the exact location of that term. It does
not prove it small, favorable, or absorbed, and does not promote the
conditional native closing criteria to a theorem.
