# Separate audit: bounded convex spread entropy

CANDIDATE_VERSION:
- bounded_convex_spread_entropy_20261025b.md
  Git blob 5f09b5cf6176ac5491d5d2d3049eeb64496c3c48.
- many_copy_fractional_spread_20261025.md
  Git blob 9fb26c31feb96c02725feda081ff5aae1e3e4da0.
- conditional_inverse_spread_entropy_20261025.md
  Git blob 47dab0b88129ba018f7b23f598ac479987340062.

REVIEW_MODE_AND_ACTUAL_PROVENANCE:
Separate LLM worker /root/signed_transport/entropy_algebra, 2026-10-25.
I authored neither BCS nor MFS/CIE. I read all three complete files and
reconstructed the calculations below. This worker had the surrounding
research context and authored separate local-entropy/future-flight probes;
this is additional mathematical scrutiny, not formal verification or an
external expert certificate. No prior BCS review verdict was supplied.

SCOPE_CHECKED_AND_NOT_CHECKED:
BCS1--5, including convexity and regularization, all-order collision and
large-jump killing, the one-dimensional pressure interpolation, the Gaussian
Fisher and transport-dual formulas, and the displayed nonlinear-heat
commutator. The MFS1 generator estimate was independently reconstructed
from the supplied proof. No full-target proof, actual-law signed transport
bound, physical-time Fisher estimate, or zero-smoothing passage is proved
by this audit.

VERDICT: NO_GAP_FOUND, within the candidate's stated auxiliary/conditional
scope. The final frozen candidate explicitly includes the uniformity
clarification recorded below.

## 1. Scope clarification incorporated in the final candidate

For BCS4.4 and the subsequent PO transfer, “uniformly bounded above” must
mean that the signed transport integral has one upper bound independent of
both the mixture cutoff e and the actual spatial convolution scale.
For the complete APC4 restart/renewal bridge it must also be uniform over
the normalized reference-law starting points, time offsets, and horizons
specified there. A bound at one fixed smoothing scale or one initial law is
not enough. The candidate already says the transport premise is unproved;
this clarification states its necessary quantifiers rather than adding a
claimed result. The author inserted these quantifiers during review; I read
the amended paragraph and froze the final hash above. No other proof change
was requested or supplied.

No assertion in BCS permits treating an auxiliary heat derivative as a
physical-time derivative. BCS5.6 remains unproved.

## 2. Bounded convex mixture and singularity

The identity

    exp(-t sum_i|V_i-Vbar|^2)
       =(Nt/pi)^(d/2) integral_b product_i exp(-t|V_i-b|^2) db

follows by completing the square. The Laplace representation of a negative
power then expresses the q=1 functional as a positive mixture of

    F(m,Q)=m^(1-N)Q^N=m(Q/m)^N.

This is a convex perspective. The same reasoning works for exponent
beta+sigma: its value need not lie below one for convexity, because the
restriction beta<1 belongs to the generator lemma, not this representation.
D_0 is an extended-valued convex functional and may be infinite on atomic
velocity posteriors; the candidate does not confuse this with boundedness.

The uniform bound is exactly

    H_e(R)<=integral_e^1 z^(kappa-1) dz<=1/kappa.

Monotone convergence in e preserves convexity and this bound.

For G_0, the substitution z=Ru leaves the prefactor R^(kappa-sigma).
The integral in u is integrable at zero because beta+kappa>0, and at
infinity because kappa-sigma<0. The lower bound from 0<u<1 is uniform for
R<=1. For H_0(0)-H_0(R), the corresponding positive integrand behaves like
u^(kappa-1) at zero and u^(kappa-3) at infinity. Since 0<kappa<sigma<2,
the stated cusp comparison is valid. All generator operations first retain
e>0, so they do not differentiate the limiting cusp illegitimately.

## 3. MFS input and collision-side reconstruction

The MFS centered negative-power increment is

    R_e^(-beta)[2-(1+t^2+2ct)^(-beta/2)
                    -(1+t^2-2ct)^(-beta/2)].

For good coordinate blocks, the second derivative in c is uniformly bounded
by the displayed multiple of t^2(1+t^2)^(-beta/2-2). The chosen c_0 therefore
makes the entire centered increment nonnegative and strictly positive on
1<=t<=2. The centered-spread identity bounds the number of bad blocks by
a structural constant independent of N. For each bad block, the possible
singularity is bounded by C|1-t|^(-beta), integrable because beta<1.
The near-zero t^2 bound is integrable because sigma<2. Increasing N gives
MFS1.1 uniformly over source configurations and e.

At a fixed spatial point, differentiating the N-fold measure functional
sums precisely those N coordinate generators while m is unchanged.
Integrating MFS1.1 with the positive z weight therefore yields BCS3.1.
For fixed e the test and its generator are bounded, justifying the indicated
bounded-test/Fubini operations in the regularized weak setting.

The tail repair is uniform: H_e lies in [0,1/kappa], so every removed
|w|>1 coordinate operator has absolute size at most a structural constant
independent of e. Multiplication by m gives the stated C m error.

For killing, write B=m^N E H_e>=0. Its direct killing derivative is
nonpositive, while m_t=-m qbar and

    (m^(1-N))_t=(N-1)qbar m^(1-N).

Thus the only adverse term is bounded by
(N-1)Q_*Phi_e<=C m. The law in question has bounded large-jump killing;
this does not justify dropping arbitrary physical-boundary loss.

## 4. Density coercivity and exact exponent

For N independent posterior samples,

    E R^2=(N-1)S.

As a positive mixture of (z^2+u)^(-(beta+sigma)/2), the function
u -> G_0(sqrt(u)) is convex and decreasing. Jensen therefore gives
BCS4.2 even with an infinite left-hand side.

Put p=(sigma-kappa)/2>0. In the low-variance region,
D_0>=c m S^(-p). With

    q=1+p/(p+1),   y=m^(1/(p+1))S,

both terms have exactly the same density homogeneity:

    m S^(-p)+m^2S=m^q(y^(-p)+y).

The positive function y^(-p)+y has a positive minimum. The high-variance
and m<1 regions are paid by m^2S and m, respectively. This proves BCS4.3
with structural constants. The endpoint case S=0 is legitimate in the
extended-valued inequality, since D_0 is infinite when m>0.

If the signed transport bound has the joint uniformity stated above,
integrating the fixed-e entropy inequality bounds the integrated D_e.
Monotone convergence then bounds D_0, after which the pressure estimate
gives the claimed L^q consequence. There is no legitimate way to obtain
this conclusion from collision coercivity alone.

## 5. Fragile transport-dual calculation reconstructed

For p_g=Q/m, the Hessian of F is

    D^2F=N(N-1)m^(-1)p_g^(N-2)
             [[p_g^2,-p_g],[-p_g,1]].

It is positive semidefinite and kills the radial vector (m,Q). Therefore,
for J=(j,J_Q),

    J^T D^2F J
      =N(N-1)m p_g^N |b_g-b|^2,

where b=j/m and b_g=J_Q/Q. This verifies BCS5.3 directly.

Using g(v)=exp(-t|v-b_0|^2) and p_g=E_pi g,

    |E_pi[(V-b)g]|^2
        <=p_g E_pi[|V-b|^2 g],

so multiplication by p_g^(N-2) gives the stated weighted Cauchy--Schwarz
bound. The positive Gaussian mixture identifies

    p_g^(N-1) E_pi[|V-b|^2g]

with the N-copy expectation in which |V_1-b|^2 multiplies the inverse
spread kernel. Bounding that kernel by z^(-beta), then integrating the
z weight, gives N(N-1)mS/kappa, uniformly in e. No unbounded inverse
posterior mass or velocity-core assumption was inserted.

Under physical free transport, every fixed Gaussian feature satisfies
U_t=-partial_x J. Integration by parts gives

    T_e=integral U_x^T D^2F(U)J

inside the positive mixture. Subtracting bU from J is pointwise algebra;
it introduces no derivative of b. Matrix Cauchy--Schwarz/Young yields
BCS5.5. With eta=(1+m)^(-1), the dual term is exactly a constant times
(m+m^2)S. The unpaid part is exactly F_e/(1+m).

For ordinary Gaussian spatial convolution, U_a=(1/2)U_xx for each feature,
so chain rule and integration by parts give BCS5.1 with the stated factor
1/2 and favorable sign.

An additional regularization check is available. If the spatial Gaussian
variance is a>0 and the underlying phase measure has mass M, regard
S_x=-(x-Y)/a as the Gaussian score of the latent original position Y.
Repeating the same Hessian/Cauchy--Schwarz calculation with V replaced by
S_x gives

    integral F_e dx
       <=[N(N-1)/kappa] integral m Var(S_x|x) dx
       <=N(N-1)M/(kappa a).

Thus the Fisher expression is finite at positive Gaussian smoothing, and
with finite second velocity moment the transport expression is integrable
by the preceding dual estimate. This supports the fixed-positive-smoothing
calculus; its 1/a bound does not provide the missing zero-smoothing trace.

## 6. Nonlinear-heat commutator reconstructed

Write a(m)=(1+m)^(-1), Hf=partial_x(a f_x), and Tf=-v f_x. Then

    H'(f)Tf=partial_x[-v a f_xx-a'(m)j_x f_x],
    THf=partial_x[-v a f_xx-v a'(m)m_x f_x].

Their difference is

    partial_x[(1+m)^(-2)(j_x-vm_x)f_x],

as in BCS5.7. Integrating over velocity cancels the bracket because
j_x m_x-m_x j_x=0. This zero mass does not give zero entropy production;
the candidate correctly retains that defect and assigns it no favorable
sign.

## Final scope

No material mathematical gap was found in BCS1--5 as auxiliary claims.
The bounded convex mixture is a valid improvement over the unbounded CIE
endpoint and the nonconvex adaptive-radius entropy. The full physical-time
signed transport/Fisher obligation remains unresolved. This audit supplies
no full-target verdict.

