# Independent audit of the global product-energy trace and terminal weight

Date: 2026-11-16 UTC. Reviewer: /root/fourier_contrast.
Identifier: A-GPE/GWT26, version 1.
Verdict: **NO_GAP_FOUND** for both stated conditional linear-map theorems.

Exact frozen targets:

- GPE26 v1, `notes/native_global_product_energy_reference_trace.md`,
  blob `6116391306d809bcd4ca9ca05af353da2af6afb2`.
- GWT26 v1, `notes/native_global_product_energy_trace_with_terminal_weight.md`,
  blob `235cad567b0e9a53700778a9426a9e8170ac92a0`.

Both exact working-file blobs were checked before this audit. The reviewer
reconstructed the semigroup transforms, both Schur bounds, full-source
duality and the tail limit. No numerical test is needed for these operator
identities. The reviewer did not participate in their derivation.

## 1. Unweighted transform, including all normalization factors

With unitary spatial Fourier transform, the reference semigroup acting
on a terminal spatial test is

    S_h f(x,v)=(2pi)^(-1/2) int exp[ik(x+hv)]
       exp[-a0 |k|^sigma h^(1+sigma)/(1+sigma)] fhat(k)dk.

The further unitary velocity transform multiplies by another
(2pi)^(-1/2); the velocity integral is 2pi delta(hk-zeta).
The two normalization constants cancel and the k integration contributes
EXACTLY h^(-1). At k=zeta/h the damping is
exp[-a0 |zeta|^sigma h/(1+sigma)]. This verifies GPE3, including the
absence of an extra Fourier constant.

For a smooth compactly supported time-space test, a positive age cutoff
justifies the calculation directly. Its ordinary velocity-L2 limit is
controlled by int_0^H h^(-1/2)||f(s+h)||_2 dh, so the formal delta
calculation identifies the legitimate velocity transform. The arbitrary
source path appears only in a phase of modulus one.

## 2. The unweighted Schur constants

Set c=a0/(1+sigma), and use the positive operator T of GPE4.
For A(t,k)=|k|^(-1/2),

    T A=|zeta|^((sigma-1)/2)
          int_0^infinity h^(-1/2)e^(-c|zeta|^sigma h)dh
        =sqrt(pi)c^(-1/2)|zeta|^(-1/2).

In the transpose, the map (s,zeta)->(t=s+h,k=zeta/h) has
Jacobian d s d zeta=h d t d k. It cancels the original h^(-1)
factor, leaving

    T^* B=|k|^((sigma-1)/2)
         int_0^infinity h^((sigma-1)/2)
                    exp[-c|k|^sigma h^(1+sigma)]dh.

The gamma parameter is ((sigma+1)/2)/(sigma+1)=1/2. Hence the
transpose constant is sqrt(pi)/[(1+sigma)sqrt(c)], with weight
|k|^(-1/2). Their product is exactly pi/a0.

Weighted Cauchy--Schwarz against the positive integral kernel gives
||T||_(2->2)^2<=pi/a0. The kernel can be viewed as a positive measure
on its input/output relation; it need not have an ordinary density in
all four variables for this Schur argument. Positive compact truncations
away from the frequency zero sets justify the unbounded weights, and
monotone convergence removes them.

Finally,

    int dv int nu(dw)|psi(v+w)-psi(v)|^2
        =2 int |zeta|^sigma |psihat_v(zeta)|^2 d zeta,

because |exp(i zeta w)-1|^2=2(1-cos(zeta w)). This proves the stated
2pi/a0 constant in GPE2. The calculation sums all ages and frequencies
in a single L2 operator; it does not use a critical block bound as if
its dyadic squares were automatically summable.

## 3. Full-source duality and strong removal of physical cutoffs

For a smooth test f, the forward reference Duhamel output pairs with
the declared source form exactly through its backward potential psi_f.
Cauchy--Schwarz is taken in the one measure

    ds dP_parent alpha_s eta_s(v) q_s(v,w) dv nu(dw).

Its first squared factor is the literal instantaneous source energy
E_src. The second is bounded, using eta_s q_s<=K and alpha_s<=A_max,
by A_max K times the expectation of the GPE2 trace. That trace holds
for EACH measurable realized path s->X_s, so expectation contributes
only M_parent. The resulting constant is exactly

    [2pi A_max K M_parent/a0]^(1/2) sqrt(E_src).

The dual functional is therefore bounded on a dense class in L2_(t,x);
Riesz representation identifies the reference output with an actual
L2 function. It is not necessary to evaluate a general L2 test at a
pointwise source path: the trace is first defined for the smooth dense
class and extended through this bound.

For a signed label b with |b|<=Cq, the identity b^2/q<=C^2q on
{q>0} proves the asserted extension. On {q=0}, b=0. All normalizations
and the square-root dependence on E_src are consistent.

For increasing finite physical annuli, the omitted energy decreases
to zero by the stated FINITE E_src premise. Apply the same operator
bound to that omitted-source difference. This proves that the outputs
are Cauchy in L2 and converge strongly. Their distributional limit is
the full-source pairing already defined by the same Cauchy--Schwarz
bound. No small mark or receiving tail survives as an unpaid error.

The full source energy is stronger than a bare bounded U assumption.
The proof correctly does not infer that energy from boundedness of U.

## 4. Shifted terminal mode and uniform Schur bound

For terminal exp(i xi v)f(x), the exact semigroup phase is
exp[ikx+i(xi+hk)v], with damping

    exp[-a0 int_0^h |xi+r k|^sigma dr].

The velocity transform enforces zeta=xi+hk, so k=(zeta-xi)/h and
again contributes h^(-1). The damping is exactly

    exp[-a0 h int_0^1 |(1-r)xi+r zeta|^sigma dr].

This verifies GWT3. The lower bound for this affine endpoint integral
is a valid compactness/norm-equivalence argument for all 0<sigma<2;
an affine zero within the interval creates no exception.

Use A(t,k)=|k|^(-1/2), B_xi(s,zeta)=|zeta-xi|^(-1/2). The row
gamma integral is

    sqrt(pi)(c_sigma a0)^(-1/2)
        [|zeta|^sigma/(|xi|^sigma+|zeta|^sigma)]^(1/2) B_xi,

bounded uniformly by C_sigma a0^(-1/2)B_xi. The transpose change
zeta=xi+hk has Jacobian h and yields precisely GWT7.

The two elementary endpoint inequalities used in GWT7 follow from
the triangle inequality and the standard positive-power comparison.
Its first split integral has integrand
|xi|^(sigma/2)h^(-1/2)exp[-c a0 h|xi|^sigma], and its second has
|k|^(sigma/2)h^((sigma-1)/2)
exp[-c a0 |k|^sigma h^(1+sigma)]. Both gamma parameters are 1/2
and both constants are C_sigma a0^(-1/2), uniformly in xi and k.
A split term whose frequency is zero is literally zero; no divergent
zero-times-infinity integral is required. Frequency-zero weight sets
have Lebesgue measure zero and are handled by the same positive
truncation as above.

Thus the norm of T_xi is at most C_sigma a0^(-1/2), uniformly over
the terminal velocity mode. This pays the complete |zeta|^sigma
jump energy with no growing |xi| moment.

## 5. Fourier-L1 terminal weights and native product normalization

Using the Fourier-integrable representative

    g(v)=(2pi)^(-1/2)int ghat(xi) exp(i xi v)d xi,

Minkowski in the Hilbert space L2(ds dv nu(dw)) of jump increments
costs exactly G0=(2pi)^(-1/2)||ghat||_1. The uniform shifted-mode
bound therefore gives GWT2. One may use the Bochner integral directly;
no approximation of a continuous Fourier measure by atoms in total
variation is needed. A finite complex Fourier measure is handled by
the same bounded strongly measurable mode family and its variation
measure. The unweighted constant mode has mass one in that convention.

The same full-source Cauchy--Schwarz as GPE then proves GWT10, with
terminal factor G0 and no sigma-th Fourier moment. The strong physical
tail argument is unchanged. For the specified smooth integrable Student
ground, g and g'' in L1 give a bounded transform near zero and inverse-
quadratic decay at infinity, so G0 is indeed finite.

The original-row domination is K=Lambda||eta||_infinity. For the
natural product source, direct substitution gives

    [r(v)g(v)/a_*] [q(v,w)g(v+w)/g(v)]
       =r(v)q(v,w)g(v+w)/a_*.

This bounds the ENTIRE receiving row by
Lambda||r||_infinity||g||_infinity/a_*. No evenness of Q_g is needed
in this positive jump-energy form. If the genuine reset intensity is
a_*, its factor cancels that denominator in A_max K exactly. Full
receiving velocities and any retained sender gate remain in the source.

## 6. The unresolved premise is correctly retained

GPE/GWT assume energy of the same field U evaluated at the FRESH product
receiver at the SOURCE TIME, integrated in the literal source measure.
Ordinary actual-law or count-weighted future bracket work is not that
instantaneous trace. Neither theorem silently replaces it. Their stated
Campbell distinction is correct.

Bernoulli entropy has phi''>=4, hence d_phi(a|b)>=2|a-b|^2, so a
paid source-time Bernoulli work would pay this source energy. This is
only a conditional implication; no such native trace estimate is proved
by the Schur calculation.

Likewise the propagated object is the declared CONSTANT-reference
bilinear source. The actual natural propagator is not substituted.
Terminal multiplication by g is paid, but dividing an arbitrary source
distribution by g changes its test increment to Delta(varphi/g) and
requires its own algebra. Any native drift, transport or nonproduct
source term remains a separate obligation, as the candidates state.

At these exact premises, both full-scale L2 theorems, their constants,
their weighted extension and their strong-tail limits are sound.
**NO_GAP_FOUND.**
