# Independent audit of the free copy with initial vertical noise

Date: 3 November 2026. Auditor: `/root/trace_geometry`.
Candidate: `copy_free_semigroup_with_initial_vertical_noise.md`, blob
`ed2b94c0f81217f0e12a22b4d4513b2486c83ed5`.
Verdict: **NO_GAP_FOUND** in MIF1--6, with the stated positive-horizon,
actual-label, and microscopic-budget qualifications retained.

## Reconstructed checks

1. Let `Phi=A integral_0^h |eta-r xi|^sigma dr+c|eta-h xi|^sigma`.
   The derivative `partial_h+xi dot partial_eta` of its first term is
   `A|eta|^sigma`; that of its second term is zero. This proves the
   reflected free PDE with the displayed nonidentity initial measure.
   In the physical-copy convolution, the hidden transport and the copy
   transport combine into divergence along the OBSERVED velocity. Its
   integral in the quadratic information perspective vanishes. The
   remaining row is exactly `K-A nu`, and genuine killing still produces
   its separate signed deletion face. There is no `c/h` subtraction.

2. The output map `(x,v)->(x+h v,v)` cancels the complete initial `G_0`
   from its first component. Integration of the Levy increments gives
   the exponent `A h^(1+sigma)/(1+sigma)` for `B_h`. The second component
   retains the correlated `L_h`, so the candidate correctly refuses to
   replace the two noises by independent ones. Data processing and its
   unnormalized version have the stated direction.

3. For each frozen hidden state, the scaled second-coordinate density
   converges by bounded-continuous stable-density translation. Its
   dominating integral is the bounded spatial marginal times
   `||p_1||_infinity`, so integrating a finite tagged prior is legitimate
   with no velocity moment. Both tag masses are preserved; Scheffe then
   proves L1 convergence. The binary information perspective is Lipschitz
   on the positive cone of two tagged densities. This proves the claimed
   fixed-h information limit. The optional beta-moment translation bound
   has the correct `c^(-beta/sigma)` and `h^(beta/sigma)` powers.

4. Physical receiving increments become `(h w,c^(-1/sigma)w)` in
   the transformed and rescaled output. Each centered translated tagged
   kernel converges in L1. The free kernel's L1 second physical-velocity
   derivative bounds the small increment by `C|w|^2 h^(-2/sigma)`;
   convolution with the initial probability law preserves this bound.
   The large increment is bounded by a fixed multiple of the mass.
   Integration against the full stable upper row gives `C Lambda/h`.
   Thus the entire signed response densities converge in L1. The
   pointwise posterior limit and its bound by one justify pairing them
   in the information perspective. This pays the full response,
   including hidden-row refitting, rather than only its entropy value.

5. Changing initial noise moves output by `(-h w,w)`, whereas changing
   physical velocity moves it by `(0,w)`. The former has the independent
   stable-channel score `C/c`; the latter has an unchanged outgoing
   component. Applying the preceding full-response convergence to a
   constant unit row proves `D_physical,c -> h^sigma D_Y`, with the
   displayed sign and scaling. No illegitimate interchange of posterior
   gradients is needed.

6. The zero-h entropy warning is necessary and correct. In the given
   two-velocity prior at `X=0`, `B_h/h` tends to zero in probability, so
   the rescaled outgoing statistic identifies the velocity tag; the
   weak limiting observation `(X,V+G_0)` does not. For a spatial tag,
   approximation in L2 of the actual spatial marginal and convergence
   `G_h^x -> 0` do identify the full-information face. Boundedness then
   pays its time-integrated version. This argument assumes neither a
   phase density nor a velocity moment.

The relative-score covariance comment uses the inherited free-copy
score bound, preserved under probability convolution; it does not
claim that broad initial noise makes the physical covariance vanish.
Integration of the response convergence is paid only on strips bounded
away from zero. The fixed-h broad limit is precisely the outgoing
problem, with its existing coefficient covariance, rather than a new
sign or contraction theorem.

## Supplement: the exact Cauchy calibration

I separately checked the append-only MIF7 at candidate blob
`98ff48ca50754756b5a1639f25222c109f5bef16`; MIF1--6 are unchanged.
The conclusion **NO_GAP_FOUND** extends to this frozen-prior calibration.

Put `epsilon=ell^2/2`, `f=kappa`, `g=kappa''`, `u=partial_a kappa`,
and `v=partial_a kappa''`. Then
`b=1/2-epsilon g/(4f)+O(epsilon^2)`. Substitution into the complete
perspective derivative gives, after the outer factor 1/2, the first
nonzero integral `epsilon(j_0-j_1) integral(g u/f)/8`; the term
`-epsilon j_0 integral v/8` vanishes. This is the displayed
`ell^2(j_0-j_1)/16` coefficient before evaluating the integral.
The Cauchy derivatives give numerator `6y^4-8y^2+2` over
`pi(1+y^2)^4`; the three stated beta integrals give exactly 1/2.
The final coefficient is therefore `h_*(j_0-j_1)ell^2/32`.
Uniform comparability of small translates to kappa and the derivative
bounds pay an integrable Taylor remainder of order ell^4.

The physical and residual rows have the same strictly positive contrast,
and `h_*=(2/A)^(1/2)` has unit natural Cauchy amplitude. MIF10 transfers
the strict sign to sufficiently broad finite initial noise at this fixed
horizon. The example is only an initial frozen spatial label; it supplies
no persistent sharp-profile or time-integrated obstruction, exactly as
the candidate states.
