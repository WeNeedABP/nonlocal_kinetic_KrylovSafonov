# Whole-note audit of conditional-clock bounded spread entropy

Date: 2026-10-25. Reviewer: `/root/rank_spread/audit_fractional_rank`.
Verdict: **NO_GAP_FOUND** for CCS1--6 in the stated auxiliary/conditional
scope. The signed physical transport estimate CCS5.2 remains an unproved
hypothesis. This is an independent LLM mathematical review, not formal
verification or external expert certification.

## CCA1. Frozen sources and provenance

I read the entire candidate `conditional_clock_spread_entropy_20261025b.md`,
Git blob `490b50db8b957cee4918349b89425c83233226df`, and the entire BCS
dependency `bounded_convex_spread_entropy_20261025b.md`, blob
`5f09b5cf6176ac5491d5d2d3049eeb64496c3c48`. I reconstructed the claims
below, then also read the existing separate BCS audit. That prior verdict
was not used as a substitute for checking the algebra needed here.

I had previously read and independently audited the whole TTC and LTB
dependencies, with respective source blobs
`3b6ece9789691c29829dfffcb14e6fb679b1f8b0` and
`7aa3f460d998b45104addb522d2fe085391c19ee`, and read the original target
in checkpoint.md. The review request identified the conditional-iid and
finite-event killing issues as fragile steps. This is therefore not a
blind audit. I did not modify the candidate.

## CCA2. CCS1: the conditional law and its moment bound

The actual LTB construction has an exogenous common q clock and independent
coordinate Gaussian marks. For the specified deterministic own-state rule,
each path is the same measurable functional of its own initial state and
marks together with the common clock. Killing that path at its own first
increment larger than one is still an own-path operation. Consequently
the paths, including their separate cemetery states, remain iid conditional
on the clock. The conditional surviving law is a subprobability measure.
Its time-t value depends only on the clock up to t; future clock increments
and unused future marks do not affect it.

The scalar approximating kernel is even and bounded above by
`2Lambda |w|^(-1-sigma)`. For the killed test v^2, with cemetery value
zero, its generator is

    integral_{|w|<=1}(2vw+w^2)Ktilde(w)dw-v^2 Q(v)
       =integral_{|w|<=1}w^2Ktilde(w)dw-v^2 Q(v)
       <=4Lambda/(2-sigma).

The odd linear term is zero in the symmetric sense. Killing avoids all
large-jump second moments. Localization therefore proves CCS1.1 with a
constant independent of a. In particular the needed time-integrated
conditional second moments are finite almost surely and in expectation.
There is no physical-boundary killing assumption hidden in this calculation.

## CCA3. CCS2: exact coupled pressure identity

Choose `Theta_delta(D)=integral_{-infinity}^D phi_delta(y)dy`; its magnitude
is at most one independently of delta. Before either coordinate dies,
the transport of `F=Theta_delta(D)A` is exactly `phi_delta(D)A^2`.

At a fixed q and fixed pre-jump states, the two Gaussian marks are
independent and each transformed increment is symmetric. Thus

    E[w_1 1_{|w_1|<=1,|w_2|<=1}]
      =E[w_1 1_{|w_1|<=1}]P(|w_2|<=1)=0,

and the analogous expression for w_2 is zero. This is independence at
fixed q, not independence after mixing over q. The exact expected jump
of F, with cemetery value zero, is therefore

    -F P(|w_1|>1 or |w_2|>1 | q,state).

Integration gives precisely `-Q_pair F`. The union bound and the scalar
stable upper bounds imply a structural bound on Q_pair. No pair-symmetry
or unconditional independence assumption is being inserted.

Dynkin consequently gives

    E integral_0^T phi_delta(D_t)A_t^2 1_{both alive}dt
      =E F_T-E F_0+E integral_0^T Q_pair F_t 1_{both alive}dt.

Every term on the right is bounded in absolute value using
`|F|<=|V_1|+|V_2|` on pair survival and the single-coordinate killed second
moment. Velocity localization is legitimate for this linear test: retained
jumps have bounded quadratic-variation rate and the killed endpoints are
uniformly integrable by the second-moment bound. This proves CCS2.3
uniformly in a and delta.

For each conditional subprobability measure, direct expansion gives

    m^2 S_v=(1/2)integral (v-v')^2 f_delta(x,dv)f_delta(x,dv').

Since rho_delta is even,
`integral rho_delta(x-y)rho_delta(x-y')dx=phi_delta(y-y')`.
Conditional iid therefore identifies its spatial integral with the
conditional coupled-pair expectation in CCS2.4. Also
`integral m S_v dx<=integral v^2 dmu^S`. Taking expectations and integrating
time proves CCS2.5. Stopping the pair for this test does not replace the
whole ensemble by an arbitrarily commonly stopped law. That distinction
is essential and correctly maintained in the candidate.

## CCA4. CCS3: arbitrary beta does not spoil convexity or singularity

For any beta>0, the Laplace representation of a negative power and the
Gaussian center identity express Phi_e as a positive mixture of
`m^(1-N)Q^N`. This is the convex perspective of Q^N. The same argument
with exponent beta+sigma proves convexity of D_e. No beta<1 restriction
enters either representation.

The bound is exactly

    H_e(R)<=integral_e^1 z^(kappa-1)dz<=1/kappa,

so the integrated entropy is between zero and 1/kappa for every clock
realization. The substitution z=Ru gives

    G_0(R)=R^(kappa-sigma)
       integral_0^(1/R)u^(beta+kappa-1)
                            (1+u^2)^(-(beta+sigma)/2)du.

The remaining integral has a finite positive limit: beta+kappa>0 controls
zero and kappa<sigma controls infinity. This proves the asserted singular
power, independently of whether beta exceeds one. The old small-beta
restriction belonged to a different collision generator; LTB is the
appropriate replacement here.

## CCA5. CCS4: full common events, latent positions, and finite killing

Fix a pre-event conditional law and a smoothed spatial location x. Its
posterior on original positions and velocities is

    rho_delta(x-y)mu^S(dy,dv)/m(x).

Sample N such latent states independently. Under the full event without
killing, positions stay fixed and the conditional velocity marks are
independent at the common q. The N-fold post-event posterior is therefore
exactly obtained by applying those simultaneous marks to these N samples.
The tail maps may differ because their latent original positions and
velocities differ; the LTB pointwise estimate permits arbitrary frozen
collections of maps. Integrating it against the z mixture, the posterior
product, and the common-clock compensator gives CCS4.1 with D_e. This is
a jump of a nonlinear conditional-law functional, not a single-coordinate
derivative of an unconditional product law.

The finite-event mass repair is also correct. At a positive measure f of
mass m, differentiation in a signed direction h of
`m^(1-N) integral H_e df^N` has two contributions. The mass-factor
contribution has magnitude at most
`(N-1)||h||_TV/kappa`; the N numerator contributions total at most
`N||h||_TV/kappa`. Integrating along the positive segment from f to g
gives CCS4.2. The bound `Phi_e<=m/kappa` handles a zero endpoint. The
constant is uniform in e and the posterior mass.

For a given q, the killed event output is a submeasure of the full event
output, including after positive spatial convolution. The total-variation
difference is exactly the lost mass, say L_q(x). Its compensator is

    integral L_q(x)nu(dq)
      =integral rho_delta(x-y)Q(y,v)mu^S(dy,dv)
      <=C m(x).

Thus replacing the full output by the killed output costs at most a
structural multiple of m in the integrated entropy rate. This proves
CCS4.3. It does not reuse the invalid infinitesimal-normalization shortcut
for a finite common event.

## CCA6. Clock compensation and fixed-positive-smoothing calculus

For fixed e>0, H_e is bounded with globally bounded velocity Hessian.
At fixed q the full expected N-sample increment is O(C_e q m), by the
centered Taylor estimate and `E sum_i |J_i|^2<=NL^2q`. Integrating this
over small q is finite because sigma<2. At large q boundedness and the
finite clock tail suffice. Killing adds the integrable lost-mass term
just estimated. After spatial integration the mass is at most one.
Therefore the entropy jumps have absolutely integrable total variation
in expectation at fixed e, and the Poisson compensator formula is justified.
The pre-event conditional law is adapted to the clock, so the integrand
has the required predictable dependence.

This calculation can be performed directly for the actual LTB process.
On each interval between its finitely many large-clock state-dependent
updates, the small-clock part is the additive baseline. Conditional on
the clock, its weak smooth-test increments are O(q), with summable q
mass. Thus it provides the conditional weak-law jump formula without
passing discontinuous state rules through a raw process limit.

At positive Gaussian spatial smoothing, the BCS transport formula also
has finite expected absolute integral. To see explicitly why the Fisher
term is finite, use the Gaussian score of the latent original position.
The same perspective-Hessian estimate as BCS5 gives

    integral F_e dx<=C_(N,kappa) M/s_delta,

where s_delta>0 is the spatial Gaussian variance and M<=1 is the current
surviving mass. BCS5's matrix Young bound with weight one then controls
absolute transport by this finite quantity plus a constant times
`integral m S_v dx`. The latter is paid by CCS1.1. This justifies the
fixed-positive-smoothing transport derivative and localization removals;
it does not give a bound as delta goes to zero. No derivative in a
smoothing parameter has been relabeled as physical time.

## CCA7. CCS5--6: coercivity, exponent, and the conditional implication

For iid posterior samples, `E R^2=(N-1)S_v`. The function
`u -> G_0(sqrt(u))` is convex and decreasing, so

    D_0(f)>=m G_0(sqrt((N-1)S_v)).

Put p=(sigma-kappa)/2. For m>=1 and small positive S_v, this bounds
D_0 below by `c m S_v^(-p)`. The exact rescaling
`y=m^(1/(p+1))S_v` gives

    m S_v^(-p)+m^2S_v
      =m^q[y^(-p)+y],
    q=1+p/(p+1)=1+(sigma-kappa)/(sigma-kappa+2).

The bracket has a positive minimum. The regions m<1 and large S_v are
covered by m and m^2S_v respectively. If m>0 and S_v=0, D_0 is infinite,
so the extended-valued inequality remains correct. This proves CCS5.1
and confirms that increasing beta does not improve q.

At fixed a,e,delta the entropy inequality has the sign

    E entropy(T)-E entropy(0)
      <=E integral T_(e,delta)^S dt
         -c E integral D_e dxdt+C T.

If the stated uniform upper bound CCS5.2 is supplied, nonnegative bounded
entropy endpoints bound the integrated D_e. Monotone convergence as e
decreases, followed by CCS2.5 and the coercivity inequality, proves
CCS5.3. Jensen for the conditional marginal gives CCS5.4 with the correct
direction. Uniform L^q bounds on the spatial convolutions, q>1, then
identify an L^q projected spacetime density as delta decreases to zero.
The corresponding occupation power is `(q-1)/q`, namely
`(sigma-kappa)/(2(sigma-kappa+1))`.

Restart and renewal statements remain conditional on the uniformities
specified in CCS5.2 and the referenced occupation bridge. No such signed
transport bound is proved here. The valid advance is compatibility of
the actual conditional-clock law with bounded convex entropy, finite-event
killing, and the pressure budget. The central physical-time signed
transport/Fisher estimate and the original Holder target remain open.
