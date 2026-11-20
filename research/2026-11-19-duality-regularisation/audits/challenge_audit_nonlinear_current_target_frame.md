# Independent audit: nonlinear current-target frame and sharp entrance debit

Date: 2026-11-19. Auditor: regularisation_challenge.

Candidate: notes/duality_nonlinear_current_target_frame_capacity.md,
current blob **78bc79df5242b181c9a7e40f82e1e0dfdca98abe**.
I read the complete preceding version
**cde24743b01fb487ae154baf4e62a03116d84bae**, read the entire revised
Section 4, and verified the other sections are byte-identical.

Verdict: **NO_GAP_FOUND in N1--N13 and the declared fixed-prior,
current-target source-frame scope.** This proves the nonlinear
first-variation and finite entrance corrections. A complete physical
current-target rectangle still has to combine the signed main generator
with the genuine material source.

## Gaussian posterior and feature carrier

Uniform Gaussian kernel total variation is O(delta), with
delta=min(q ell,1), by the covariance heat derivative and contraction.
The two coloured output laws therefore differ in L1 by O(M delta).
The pointwise posterior identity
\[
 n|\beta'-\beta|\le|n_1'-n_1|+|n'-n|
\]
has the correct unprimed carrier. The two first variations are bounded
by one and are 2-Lipschitz in beta. Splitting the COMPLETE outer test
difference into the kernel change and posterior change, then integrating
against nu_i, yields N4. Conditional Jensen places the posterior change
under n_i, and summing gives n. Thus the bound is in g_i mu, exactly as
needed; it is not an unweighted original-history estimate.

The exact root identity N5 retains sqrt(g_i). Cauchy--Schwarz pairs this
factor with N4 and pairs the other factor with the actual current root
capacity. The remaining r_i term costs c(q). This proves N6 without a
rare-prior uniform derivative claim.

The full-q integral of delta is
c_a ell^a[1/(1-a)+1/a], finite precisely for 0<a<1. The square root
capacity pairing gives N8. The signed current receiver and original
variance label remain present.

## Sharp finite entrance calculation

For the concave Brier perspective, direct subtraction gives exactly
\[
 B(y)-B(x)-DB(x)(y-x)
 =-n_y(\beta_y-\beta_x)^2.
\]
The negative sign is material for the entrance lower bound.

I independently derived and checked the revised constant-one inequality.
For root vectors u=sqrt(x), v=sqrt(y),
\[
 \beta_y-\beta_x
 =\frac{\det(u,v)(u_0v_1+u_1v_0)}
        {\|u\|^2\|v\|^2}.
\]
The cross sum is at most ||u||||v||, so
n_y(beta_y-beta_x)^2<=det(u,v)^2/||u||^2<=||v-u||^2.
Zero totals are handled by the bounded posterior convention or the
separate elementary mass bound.

Common observation contracts this joint coloured Hellinger distance.
The exact pre-observation identity is
\[
 \sum_i\int(h_i-\sqrt{g_i})^2d\mu
 =c(q)-\sum_i\int\operatorname{Var}(\sqrt{G_i})d\mu.
\]
The linear variance debit is at most the subtracted variance because
the first variations lie in [0,1]. Thus the entrance concavity and
variance debits TOGETHER cost at most c(q), with constant one, as in
N11a. The separate covariance-frame replacement N6 still costs its own
capacity term. The revised note retains that distinction.

## Actual future clock and limits

For current-target G_i at the same physical time as the mark, the
capacity depends only on the original past and current endpoint row.
The strictly future Gramian is independent of that data. Its inverse
moment scales as r^{-1/2} at exponent a/2. Taking the uniform test
bounds first, then averaging that future clock, is legal and does not
condition a source inequality on it. Cauchy--Schwarz in physical time
and integration in lag give N13:
C_b sqrt(M_bar T R K_cap)+C R K_cap.

The signed main term is deliberately NOT asserted to have total
variation controlled by root capacity. It must be combined with the
actual material derivative and compensated original generator before
passing the full original source limit. At a smooth localized classical
stage this pairing can be performed in the original generator
convention; a new law is not supplied by the estimate.

The static allowance of a q-dependent incoming measure in Section 3 is
correct for N8 with its declared mass/capacity bounds. A subsequent
physical source cancellation requires the actual Palm incoming prior;
one may not replace that prior by an unrelated q-dependent family.
The exogenous original marking is the intended source of the necessary
prehistory/current-mark separation.

The candidate solves the precise first-variation debt left in the
fixed-test predecessor. It does not itself certify the complete
current-target physical rectangle or a strict communication gate.
