# Independent audit: global subexponential polynomial upper ledger

Date: 2026-11-13 UTC. Auditor: /root/smooth_baseline.
Candidate: SPC-G v1, exact blob e489322fab3867442e0928e481de3d1d6f650e41.
Source: notes/global_subexponential_polynomial_upper_ledger.md.
Verdict: **NO_GAP_FOUND for the stated global one-sided finite-degree
ledger, degree-uniform physical constant and value/source faces.**
The actual polynomial transport estimate and any infinite-space passage
remain open.

## 1. Exact sources and the scope being audited

I read SPC-G fully, together with:
- SPC v1 1e1b06e24fc87de902e1325ee228a517ba72051d;
- its independent audit 3a29c1e0905034fa5076f0f29f3d6a774a54cfdd;
- PGRS v1 3c8c348a7e3b15516f1748669c431284c87ee92b;
- HBA v1 1a995bcfbe23f20babad874b4c5dd4c7a3b847aa;
- NLA v2 a0b78dd9cf86ae5c47327a3028c7754b878fd8e9 and the
  previously read GSR/LFB same-profile inputs.

I reconstructed the combined pointwise inequality needed from SPC
before checking the new global passage. The result concerns the
NONCONSERVATIVE endpoint-weighted original measure g(v)M_t/a0.
The reaction is retained. It is not a current inequality for the
separate conservative subexponential ground-state process.

All polynomial degrees in this note are finite at the stage where
the current is differentiated. The dimension, beta, g, and artificial
receiver rho remain fixed when degree varies.

## 2. Exact measure and actual receiving law

Multiplying the original weak equation for M_t by g gives

    partial_t(g M_t/a0)
       =(T+L_Q)^*(g M_t/a0)+V(g M_t/a0)+1_(a,b) B_tilde,

with Q=qg_+/g and V=L_qg/g. This follows by testing against phi and
using L_q(g phi)=g L_Qphi+phi L_qg, with the canonical small drift
included in L_Q. It has the displayed positive forward reaction.

The genuine source receiver is eta_g=r0 g/a0. Its integral is one,
so the actual source (s,x,I) masses are unchanged. The independent
observation receiver is rho, which can be exp(-<y>) normalized.
It is not silently substituted for eta_g. Both are positive bounded
smooth densities, but they serve different roles.

The finite population may have mass different from one after weighting;
all risks and normal equations are homogeneous in that mass. Only
conditional probabilities at a positive output mass are normalized.
No small birth-time fiber is divided out.

## 3. Endpoint moments and the fixed-degree transport bounds

For every finite k, multiplying by g at the current endpoint gives

    int |v|^k dM_tilde
       <=a0^(-1) sup_v |v|^k g(v) M_t(1).

This uses no k-th moment of the original incoming V. Combining with
the independent rho, which has every polynomial moment, gives all
needed D=V-Y moments in the same fixed dimension.

For clarity I reconstructed G5. Conditional on (O,X,V), set
Y=b+r z, b=(O-X)/tau and r=epsilon/tau. Bounded grad log rho
bounds the ratio rho(b+rz)/rho(b) between exp(plus or minus C r|z|).
On a fixed positive tau interval r lies in a fixed compact positive
interval. The relevant polynomial norms under these two Gaussian
weights are equivalent finite-dimensional norms. Since P(V-b-rz)
is an arbitrary degree-N polynomial in z, the derivative estimate
has constants independent of the translation V-b. Mixing over the
actual conditional parent preserves that estimate.

Taylor expansion from D to zero, conditional Cauchy--Schwarz, and
G5 then give G6. For the regression predictor,
E[p_N^2|O]<=E[I^2|O]<=1. For h_N, use its bounded-score projection
bound. After conditional Jensen/Cauchy--Schwarz and integration,
moments of order at most 4N+2 pay G8 and the boundary quantity
E[|D|R_N^2]. There is no inverse factor of the total population mass.

If M_t(1)<=C(t-a), every unconditional moment in this argument has
that same vanishing mass factor. Thus the transport estimates remain
integrable up to t=a; the degenerating Gram matrix at exactly a need
not be inverted.

The constants in these legality bounds depend on N and the positive
floor. The source does not place those constants into the structural
physical coefficient in G11--12.

## 4. Score identity and the actual transport

The joint conditional kernel is

    rho(v-d) phi_epsilon(o-x-tau(v-d)).

At fixed physical t, differentiation gives exactly

    (partial_o-tau^(-1)partial_d)kernel
       =tau^(-1)grad log rho(Y) times kernel.

Differentiating the conditional polynomial normal equations and
integrating d by parts therefore proves G7. The proof is purely an
observation identity; it does not require the underlying measure to
be conservative. All derivative tests are justified locally first
and by the finite moment estimates above.

The term D.grad_D p_N has degree at most N. It is orthogonal to R_N
conditioned on O. Thus

    2E[R_N D.grad_O p_N]=2E[R_N D.h_N]

globally after the same cutoff passage. The actual score remains
correlated with the parent and I.

## 5. Local derivative and envelope legality

For output O restricted to a compact set, the polynomial coefficients
and their required local derivatives are bounded. For frozen O,Y and
I in {0,1}, the test

    v -> g(v)[I-p_N(O,v-Y)]^2

and its first two v derivatives are bounded uniformly in incoming v
by a fixed polynomial in |Y|. Subexponential g and its derivatives
absorb every finite power of v. The full original stable-comparable
L_q therefore has the same polynomial-in-Y bound. Rho has all moments,
so this local COMBINED original action is absolutely integrable.

The local moment matrices are absolutely continuous in tau by the
original Dynkin formula and literal source. Their output derivatives
come from the fixed Gaussian smoothing. Strict positivity of the
conditional joint kernel makes each Gram matrix positive definite.
On compact t>a, positive-tau and output sets its inverse is bounded.
The minimizing coefficient derivatives lie in the same polynomial
space and vanish in the envelope derivative by orthogonality.

Along the reverse characteristic, the explicit output derivative Y
and reversed real transport -V combine to -D. A physical velocity
jump leaves O fixed and changes D by w. Therefore the only cutoff
boundary is -E[R_N^2 D.grad chi_R], and the physical line in G10 is
precisely -g^(-1)L_q[g(I-P)^2] with P(v)=p_N(O,v-Y) frozen.

The literal positive forward birth source has the negative sign
displayed in G10. Its loss uses eta_g for real receiving V and rho
for auxiliary Y. No ratio B_tilde/M_tilde is used.

## 6. Degree-uniform pointwise physical inequality

The required SPC9 inequality reconstructs as follows. Because
0<beta<1,

    g(v+w)/g(v)>=exp(-|w|^beta),

while the small natural row, its canonical drift, and the small
potential are uniformly bounded. A compact frequency Gevrey cutoff
with order chosen between beta and one gives a reproducing kernel
whose spatial decay beats exp(-|w|^beta). Its nonzero polynomial
moments vanish, so it reproduces every finite polynomial.

The associated frozen small-generator kernel H_v has a uniform
weighted L2 norm against [Q(v,w)nu(dw)]^(-1). Split its action into
small increments of P and large receiving residuals i-P(v+w).
Cauchy--Schwarz and Young spend half of each corresponding favorable
form, with constants independent of polynomial degree.

Crucially the large combined original action is

    -int_large Q(v,w)|i-P(v+w)|^2nu(dw)
       +|i-P(v)|^2 int_large q(v,w)nu(dw).

The unbounded natural large rate multiplying the incoming residual
has canceled against the reaction BEFORE estimation. The remaining
original large rate is uniformly bounded. This proves the single C
in SPC9 and hence G11.

No uniform conservative bound |L_QP|^2<=C Gamma_QP is being asserted.
The retained full large form is a receiving LOSS, not the full large
increment square.

## 7. The new global one-sided passage is valid

Use an increasing sequence of nonnegative compact output cutoffs.
The conditional minimizing p_N is unchanged by multiplication of
its output objective by such a cutoff. Thus G10 and the pointwise
inequality produce G11 for that same field.

On every fixed positive interval, the two risk faces converge by
domination. G8 gives dominated convergence for the signed transport.
The output boundary tends to zero because

    int |B_R| <=C/R int E[|D|R_N^2].

Each cutoff favorable small square, full large receiving loss, and
literal birth loss is nonnegative and increases as the output cutoff
increases. Move all three to the LEFT of the integrated inequality
before passing to the limit. Monotone convergence then proves G12,
and its finite right side forces finiteness of the retained forms.

This is not circular. Global integrability of the receiving or
source form was not assumed; it follows from the one-sided estimate.
No assertion that B_tilde has a bounded density ratio to M_tilde
enters the argument.

The zero initial physical face also passes correctly. The true
source mass bound gives M_t(1)<=C(t-a), the endpoint moment and
transport bounds retain that factor, and
E_N<=M_tilde(1)/4 tends to zero. First pass on t>a, then use
monotone nonnegative forms to reach a.

G12 remains an upper ledger. It does not prove separate absolute
integrability of V R_N^2, the full Gamma_Q p_N, or R_N L_Q p_N.
Their cancellation is essential and the source explicitly preserves it.

## 8. Fine and literal source faces, with exact order

SPC19 compares the endpoint weight to the conservative STUDENT law
on the SAME original product-born paths:

    (a_Student/a0)(g/g_Student) exp(int V_Student).

The ratio and the old Student potential are bounded on the fixed
prefix. This transfers the nonnegative original theta fidelity,
then its physical-time integral. It does not transfer a different
posterior or replace the new reaction generator.

For epsilon<=tau_min, the independent displacement tau Y+epsilon Z
has the needed moment C tau^b. The HBA absolute-time classifier sees
the actual t=T-tau and needs no latent S. Its fixed-population layer
cake proves G13. Scalar predictors are included at every finite
degree, so its constant is degree-independent in this fixed dimension.

At a literal birth the exact joint output kernel is

    tau^(-n) E_Z[
      rho((o-x-epsilon Z)/tau)
      eta_g(d+(o-x-epsilon Z)/tau)].

On the fixed birth strip tau is bounded above and below by positive
constants. Compact x,o,d and |Z|<=1 give a uniform positive lower
kernel bound; bounded rho and eta_g give the upper bound. The
unchanged common birth-time color masses therefore imply a positive
full-observation Bayes loss, hence G15 for every polynomial predictor.

The positive fine floor, epsilon and every finite degree are held
fixed for the local/classical passages. The useful physical C and
the two value faces are uniform in degree; the differentiability
constants need not be. Any later degree limit must still prove its
own transport control or graph-norm passage.

The remaining actual transport obligation is explicitly stated in
SPC-G. All finite endpoint moments alone do not justify polynomial
completeness, multiplication closure, or convergence of that current.
The original Hölder target has not been resolved.
