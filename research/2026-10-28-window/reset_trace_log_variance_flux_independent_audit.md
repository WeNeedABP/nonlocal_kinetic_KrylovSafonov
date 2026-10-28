# Independent audit of logarithmic variance production and singular cubic flux

Date: 2026-10-28. Auditor: `/root/entropy_approximation/square_dini_audit`.
Candidate: `reset_trace_log_variance_flux_diagnostic.md`, LVE1--5,
frozen final source blob `0ff0640d776680184be97ccd41c46cc2a6fb9034`.

Verdict: **NO_GAP_FOUND** in the local positive-variance identity and the
actual finite-activity diagnostic. As always for a logarithmic variance,
the identity is understood on the region where theta is positive. The
candidate's stable-law application and compound-Poisson example satisfy this
condition at positive times. The original source blob
`3b734cf3e97af1af859f8122ffbef02ced1ac26b` was audited first. Its generic opening
phrase also allowed a deterministic free velocity, for which the expression
is undefined; the author added the explicit positive-variance domain after
this audit clarification. The final source includes that harmless repair.

This is a fresh reconstruction, not a self-review or a formal verification.
The complete candidate and TBR were read; BQP1--4 were read for the candidate's
short-window retention statement. VSF was read for context, but the new
additive-jump calculation below is reconstructed directly and does not rely
on importing a receiving-reset formula.

Frozen dependencies:

- `temporal_binary_regression_system.md`,
  `5cdf2d3b0e4ad31c7eae853d0fffbc2763effcdb`;
- `reset_trace_ballistic_weight_quadratic_production.md`,
  `b2d447a5288200e28828e7810183b273434e0d3b`, BQP1--4 only;
- `weighted_variance_singular_flux_probe.md`,
  `bff03d0a61fee5a60651651dcf960dbbc6482cf9`, contextual comparison.

## 1. Exact local logarithmic identity

From the actual moment equations,

    D_t p=-p u_x,
    D_t theta=a/p-2u_x theta-(J_3)_x/p.

On theta>0 these give

    p D_t log(theta/p^2)=a/theta-(J_3)_x/theta.

Use `partial_t(pF)+partial_x(puF)=p D_tF`, and then add the derivative
of `J_3/theta`. The resulting right side is exactly
`a/theta-J_3 theta_x/theta^2`. Thus the power p squared, both signs, and
the cubic flux in LVE1.1 are correct. This is a local identity; global
integration additionally requires the flux and entropy limits the source
explicitly reserves. No uncontrolled global limit is used in LVE4--5.

The observation-score estimate is also legitimate. Differentiating the
centered variance removes the derivative of u, and differentiation of the
normalizing p contributes a second score term. Consequently
`|theta_x|<=2||s_x||_infinity theta`. Moreover,

    |J_3| <= sqrt(q M_4),
    |J_3|/theta <= p sqrt(M_4/q).

In TBR's stated quantitative regime these yield only an absolute integrated
cubic bound of order `(1+log(1/r))/r`; no sign or cancellation follows from
these inequalities.

## 2. The example has the exact stated actual characteristics

The displayed finite Poisson sum has `X'=V`, independent additive marks
with even density gamma, bounded jump size and zero symmetric drift.
Its velocity generator satisfies `LV=0` and `L(V^2)=lambda_0 m_2=a_0`.
Thus both first two current rows have zero divergence and the next moment
has source exactly `a_0` times the actual spatial law, including its atom.
All finite-horizon exponential moments follow from the compound-Poisson
exponential formula and `|X_t|<=T R N_T`. The no-jump atom has mass p_0 and
is not invariant under future jumps. It cannot be treated as a closed
subprocess with zero source.

The auxiliary BQP short-window statement indeed does not need the stable
lower bound in this example. For `h/r<=1`, the positive weight ratio R_h
and its reciprocal are uniformly bounded on the fixed mark range. Hence
`|ell_h|+H_h<=C` and `a_h>=c a_0>0`. The same exact product identity,
`beta_h^2<=a_h H_h`, backward ballistic cancellation and conditional
Gronwall argument give the stated near-identity matrix retention with a
positive multiple of delta. Constants may depend on the fixed mark law.
This verifies the claim without extending BQP's large-window stable scaling
to a finite-activity kernel.

## 3. All jump populations and their traces

Conditional on exactly one mark at clock s, put h=t-s. Integrating
`delta_(hw)(x)` over `0<h<t` gives the factor `1/|w|` and the condition
`sign w=sign x`, `|w|>|x|/t`. The one-jump formula LVE3.1, including its
factor `lambda_0 exp(-lambda_0 t)`, follows.

For n>=2, condition on ordered clocks and set h=t-S_1. Solving for W_1
in `X_t=hW_1+sum_(k>=2)(t-S_k)W_k` gives a spatial density bounded by
`||gamma||_infinity/h`. The density weighted by `|V_t|^j` is bounded by
`(nR)^j||gamma||_infinity/h`, since all contributing marks have magnitude
at most R. For fixed clocks it is continuous in x: the explicit W_1
integrand is a polynomial times a translate of the smooth compactly
supported gamma, integrated against the remaining marks.

After integrating the remaining ordered clocks, the absolute bound is

    exp(-lambda_0 t)lambda_0^n (nR)^j||gamma||_infinity
       * t^(n-1)/[(n-1)(n-1)!].

It is summable for j=0,1,2,3, uniformly on a bounded time interval.
Dominated convergence, with clocks normalized by t on positive-time strips,
gives joint continuity near x=0. Simultaneous sign symmetry makes the
odd higher-jump moment densities zero at zero.

The one-jump integrals then give precisely the source's logarithmic m_0
coefficient, the traces `+/-lambda_0 p_0/2` for m_1, and
`+/-a_0 p_0/2` for m_3. The one-jump contribution to m_2 at zero is already
strictly positive, and all higher-jump contributions to m_2 are nonnegative.
Thus `M_2(t)>0`. In particular the jump of the cubic moment density is
`a_0 p_0`, matching the singular quadratic source. The momentum flux m_2
is continuous, consistently with its zero first-moment source.

## 4. Rescaled convolution, including derivative domination

For j=1,2,3 the absolutely continuous moment densities are globally bounded
at each fixed positive time, by the one-jump integrals and the preceding
summable bound. Their one-sided traces imply, uniformly on compact z sets,

    (m_1*phi_r)(rz) -> (lambda_0 p_0/2)H(z),
    (m_2*phi_r)(rz) -> M_2,
    (m_3*phi_r)(rz) -> (a_0 p_0/2)H(z).

To see the uniformity directly, write the convolution as an integral of
`m_j(ry)` against `phi(z-y)`. The compact-z supremum of the latter is
integrable in y. The same is true of `|phi'(z-y)|`. Dominated convergence
therefore also gives `r(P_r)_x(rz)->0` and a finite limit for `r(j_r)_x(rz)`.

For the spatial mass, let mu_ac be the finite atomless part. Its potentially
logarithmic density need not be differentiated. Instead,

    r(p_ac*phi_r)(rz) = int phi(z-y/r) mu_ac(dy) -> 0,
    r^2 partial_x(p_ac*phi_r)(rz)
                     = int phi'(z-y/r) mu_ac(dy) -> 0.

For y!=0 both integrands tend to zero uniformly on compact z sets; they
are uniformly bounded, and mu_ac has no atom at zero. Dominated convergence
proves both assertions. Adding the exact atom gives
`r p_r(rz)->p_0 phi(z)` and `r^2(p_r)_x(rz)->p_0 phi'(z)`.

Now `j_r=O(1)`, `p_r` is of order `1/r` on compact z sets, and
`r(j_r)_x=O(1)`. Expanding `q_r=P_r-j_r^2/p_r` gives

    q_r(rz)->M_2,           r(q_r)_x(rz)->0.

Consequently `theta_r(rz)/r->A(z)=M_2/(p_0 phi(z))` and
`(theta_r)_x(rz)->-M_2 phi'(z)/(p_0 phi(z)^2)=A'(z)`.
The terms `-3uP+2u^3p` in the centered cubic moment vanish, giving LVE4.1.
All divisions are safe uniformly on compact z sets because p_0, M_2 and
the compact minimum of phi are positive. The estimates are locally uniform
in positive time, so the lower-divergence assertion on positive-time strips
is justified too.

## 5. Exact constants in the two core limits

Changing variables `x=rz` gives

    r int_(|x|<=Mr) p_r/theta_r dx
       -> (p_0^2/M_2) int_(-M)^M phi(z)^2 dz.

For the cubic term the same change of variables and derivative limit yield

    r int_(|x|<=Mr) J_(3,r) theta_(r,x)/theta_r^2 dx
       -> -(a_0 p_0^2/(2M_2)) int_(-M)^M H(z)phi'(z)dz.

Since `H'=2phi`, H is odd and phi is even, integration by parts gives

    -int_(-M)^M H phi'
        =2 int_(-M)^M phi^2-2H(M)phi(M).

The source `a_r=a_0 p_r` has the corresponding limit
`(a_0 p_0^2/M_2)int_(-M)^M phi^2`. Their difference is precisely the
remaining core-boundary quantity
`(a_0 p_0^2/M_2)H(M)phi(M)`. It vanishes as M tends to infinity.
Thus the two *iterated scaled-core limits* coincide, with the source's
sign and factors of two. This calculation asserts no global entropy limit
and does not interchange the two limits.

Also `det[[p_r,j_r],[j_r,P_r]]=p_r q_r` is of order `1/r` on this core,
whose spatial width is O(r). Its core integral is bounded, whereas the
inverse-variance integral diverges like `1/r`. The two conclusions are
compatible.

## Scope and remaining obligation

The most delicate analytic step is the derivative convergence needed in
the cubic term; the preceding finite-measure domination and bounded-density
arguments justify it explicitly. The noninvariant singular subpopulation
is balanced by a flux from the complementary absolutely continuous
population. Isolating that carrier before applying the nonlinear entropy
identity would lose this flux.

No substantive gap was found. The example has finite activity and lacks
the stable lower bound. It refutes only an attempted closure based on zero
row divergence, uniformly positive quadratic source and the stated
short-window retention. Excluding analogous singular carriers under the
actual stable law still requires the information supplied by its original
infinite-activity dynamics; no such exclusion is proved here.
