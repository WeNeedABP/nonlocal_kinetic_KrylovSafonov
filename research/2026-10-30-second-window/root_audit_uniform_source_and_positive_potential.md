# Independent reconstruction: bounded self-source and dominated positive potential

Date: 2026-10-30. Reviewer: /root. Review mode: mathematical reconstruction of independently written worker proofs; no formal verification and no target resolution.

CANDIDATE_VERSIONS:
- geometry_bounded_source_uniform_prior.md (USP), 743ccf23a4f1c9a795ce3af8c0b1424b9fe904d2.
- flux_dominated_source_positive_potential.md (DSP), 594ad66a7729640d88deed20985694df21d77d71.
- flux_potential_reaction_counterdiagnostic.md (PRC), 1fb04fa1005c45f064cc7a6f3998dea8974dfe3c.

VERDICT: NO_GAP_FOUND in the stated auxiliary conclusions. The reaction counterdiagnostic is confined to sigma<1 and is not an admissible original law. No recent-cohort same-row identity, communication theorem, or unrestricted Holder estimate is established by these sources.

## 1. The 2-W marked product

Let W=2^(-N) for the inherited independently marked actual receiving jumps, with receiving intensity q h(v)gamma(v')dv' and h bounded and strictly positive. The selected rate is bounded, so W_t>0 at every finite t. At a selected jump,

    Delta(2-W)=W_-/2.

The exact product identity uses the prejump weight in the original test increment and the POSTjump test value in the weight increment. This produces the positive Gaussian source

    lambda(dt,dx)=(q/2)E[W_t h(V_t)delta_Xt(dx)]dt,

with the postjump receiving Gaussian already integrated separately. The factor 1/2 is correct. The jump cross term is included in this postjump source value.

Since 1<=2-W<=2, the new population mu=rho+beta is uniformly comparable to rho. Its source coefficient relative to the base m is

    a=(q/2) E[Wh(V)|(t,x)]/E[2-W|(t,x)],

which is strictly positive m-almost everywhere and bounded by q||h||infinity/2. No uniform positive LOWER bound is claimed. The initial measure is rho_0. The total source mass is E(1-W_T)<=1 by the constant test.

Disintegration of the (2-W)-weighted collision measure gives an even stable row k_mu. Because the bit is already base readable in dt occupation, both colored collision measures are restrictions of the same measure; their conditional row is therefore the same. This does not identify the rows of differently history-weighted cohorts. In particular the conservative old population rho need not satisfy the k_mu equation separately.

The pathwise sum of weighted birth descendants is beta. With the actual birth disintegration retained, the Volterra identity mu=H+T_a mu follows, H=rho. The bounded coefficient gives the factorial iterate estimate. The asserted uniqueness is uniqueness for this FIXED integral kernel, after any needed fixed probability extension outside its source support; it is not a martingale-problem or arbitrary Borel PDE uniqueness theorem.

The classifier-risk comparison follows by using the same estimator under the two dominated measures and then taking infima. The all-partial-coupling cost comparison follows by dividing a new coupling by two. Both retain the same physical observations and fixed prior. They give no better than the explicit inverse-age bound for normalized recent cohorts.

## 2. The stable-tail potential and the correction kernel

In d=1, put a=2-sigma and

    h_sigma(v)=integral_(r>=1) sigma r^(-1-sigma)
                                exp(-|v|/r)/(2r)dr,
    p=(j_a+h_sigma)/2.

The substitution u=|v|/r gives the displayed positive incomplete-Gamma expression and proves h_sigma comparable to (1+|v|)^(-1-sigma). The mixture is a probability. The Bessel semigroup j_a*j_a=j_(2a), its elementary near-zero bounds, exponential tail, and the polynomial convolution inequality prove p*p<=Cp.

I independently changed variables in BPF's scalar correction:

    b_a(v)=(sigma/2)int_0^1
                  s^((sigma-1)/2)j_a(sqrt(s)v)ds
          =int_1^infinity sigma r^(-1-sigma)j_(a,r)(v)dr.

Its near-zero behavior is bounded by j_a and its tail by h_sigma. Thus b_a<=Cp. All four convolution comparisons in DSP4 follow without regularity of a prior measure.

The exponential resolvent identity is distributional:

    ell_r''=r^(-2)(ell_r-delta_0).

It gives h_sigma''=g_sigma-kappa_sigma delta_0, with g_sigma>=0, g_sigma<=h_sigma and total mass kappa_sigma=sigma/(sigma+2). The delta term is essential and is retained. BCT's independently explicit Gaussian mixture for j_a'' gives a positive jump operator with small-mark order sigma. Their average has the same positivity and order. Rescaling yields exactly

    partial_vv p_R = R^(sigma-2) B_R.

## 3. Source domination with the same convolution

Adding c c_sigma R^(2-sigma)h_(sigma,R)*mu to BPF's positive flux makes its lower baseline exactly 2c c_sigma R^(2-sigma)rho, rho=p_R*mu. The original identity is preserved by subtracting the corresponding second derivative from the finite signed source. This gives the positive scalar coefficient bounds.

Every convolved source term is bounded by C R^(-sigma)rho:

- the BPF scalar correction uses p*b_a and p*j_a;
- departure from marks larger than R uses its bounded rate;
- receiving from those marks is bounded by T_R*mu, with T_R<=C R^(-sigma)h_(sigma,R);
- the added resolvent correction uses p*g_sigma and kappa_sigma p.

All comparisons are positive-kernel inequalities before disintegration. They apply to singular spacetime priors. Each source term has zero velocity mass on its base fibre. The resulting c_R is bounded, but still the exact functional of the same original row and measure.

The current is p_R*(v mu). It is locally finite in velocity: on compact observed velocities the far-input contribution is bounded by the polynomial tail times |u|, while bounded-input contributions are integrable by Tonelli and p_R in L1. Pointwise infinities of a density at an atom are harmless to this local measure statement. The current must not be replaced by v rho.

The same kernel p_R is used for the density, the current and source convolution. All operations preserve multiplication by a Borel spatial color. No hidden finite-variance premise is used: p_R has infinite second moment at every stable order, so the separate finite-variance VOC estimate does not apply directly to this kernel.

## 4. Counterdiagnostic and the exact preserved difficulty

For sigma<1, a=2-sigma>1 makes j_a bounded near zero, hence h_sigma/p is bounded above and below. Set a(v)=h_sigma/p and c(v)=kappa_sigma-(p*g_sigma)/p. Then c is bounded, has zero p-weighted integral, and

    B(a p)+c p=p''*h_sigma+kappa_sigma p-p*g_sigma=0.

With arbitrary singular spatial m, the static paired measure mu=m delta_0 and rho=m p has current zero and solves that auxiliary equation. It cannot solve the original stable equation: a nonnegative velocity test zero near zero and positive on an annulus has a strictly positive original generator at v=0.

Thus source domination and scalar collision positivity, even with the exact potential/current pair, cannot by themselves close communication. A proposed closure must retain the source's same-row functional relation or further actual ancient-field information.

MOST_FRAGILE_STEPS_RECONSTRUCTED: postjump weighted source; same-color versus age-conditioned rows; Volterra kernel scope; correction-kernel scaling; distributional delta in the tail-potential derivative; conjugated-source domination; preserved nonstandard current.

SOURCE_AND_HYPOTHESIS_CHECKS: inherited EBS/CVR actual marking and BPF/BCT formulas read in their precise sources; no new symmetry, initial density, uniform source lower bound, global velocity moment, or geometric regularity premise introduced.

