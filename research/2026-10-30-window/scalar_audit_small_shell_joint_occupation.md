# Independent audit of the small-shell joint occupation estimate

Date: 2026-10-30. Reviewer: /root/scalar_defect.
Reviewed source: cutoff_small_shell_joint_occupation_response.md,
frozen ca310024bb28c5d9029029d5f69f7c8c61813722.
Result: NO_GAP_FOUND in the stated finite-action, scalar-history theorem.

I read the complete source and reconstructed its probability duality,
Fourier multiplier, transverse stop and normalization. I previously
audited the full GQA dependency at ae9105d05414ada52e2324c29c989b9ae4b5a1a8
in scalar_audit_scalar_gram_action.md,
423c82035d19a7f96f9c299de0a77b0507382bfd. I did not originate the SJO
resolvent calculation. The unrestricted target is not resolved by this
audit or by SJO.

## SJA1. Given-law comparison and bracket identity

The inverse likelihood is built from the existing perturbed law, rather
than from a separately assumed solution of its martingale problem.
GQA's hypotheses give equivalence with a scalar reference on the full
finite horizon and the forward density Z. The pathwise quadratic-action
bound transfers across this equivalence. Since the actual row is scalar
before a, Z is identically one there, even when the row after a depends
on the entire preceding history.

The square identity for the forward stochastic exponential is exactly

    E0 integral Z_(s-)^2 theta_s(w)^2 a0 nu(dw)ds
                  =E0 Z_b^2-1<=exp(A)-1.

There is no extra continuous martingale term: this likelihood is the
pure-jump stochastic exponential specified by the row change. The full
finite-action construction and its zero symmetric drift were checked
in the GQA audit and are not replaced here by a finite-activity assumption.

Under the scalar reference, deterministic jump characteristics identify
the stable increments relative to the retained filtration. The conditional
expectation martingale of F_g=integral_J g(t,X_t)dt is the accumulated
integral plus u_g(s,X_s,V_s). Its jump at (s,w) is precisely Delta_w u_g.
The product rule with Z therefore gives (SJO2.4). Contributions before a
vanish because the likelihood is constant there. Smooth compact g is
bounded; bounded velocity derivatives on the finite horizon and the
stable square-jump bound justify localization and the bracket integral.
Cauchy--Schwarz gives (SJO2.5) with the exact small-mark support of theta.
No phase-Markov property of the perturbed row is used.

## SJA2. Scalar phase density and the complete resolvent multiplier

For every initial probability, the scalar phase increment density has
the bound C s^[-d(sigma+2)/sigma]. Indeed the Fourier characteristic
contains integral_0^s |eta+r xi|^sigma dr. After scaling to [0,1], the
integral is a positive norm to the power sigma on the finite-dimensional
space of affine functions; its zero set is only eta=xi=0. Compactness
of the unit sphere therefore gives the displayed coercive bound in
|eta| and |xi|. Fourier inversion gives the density bound. Mixing
arbitrary initial translates preserves it, so initial moments are absent.

The time extension U_g in SJO3 is legitimate: when s is in J, the added
portion after b contributes zero because g was extended by zero. Its
(time,space) Fourier transform is

    ghat(omega,xi) integral_0^(L delta^sigma)
       exp[i h(omega+xi.v)]exp[-c0 |xi|^sigma h^(1+sigma)]dh.

In d=1, Plancherel in v transforms the square of its velocity difference
into 1/|xi| times the integral of
exp[-2c0|xi|^sigma h^(1+sigma)]|exp(i h xi w)-1|^2 in h.
The temporal frequency drops out exactly. Integrating in w produces
I_delta(h xi), without replacing a difference of squares by a square
of an integral.

With p=1+sigma, xi=delta^-p zeta and h=delta^sigma r, the prefactor is
delta^p/|zeta|. At |zeta|<=1, the global elementary bound I1(q)<=Cq^2
gives C_L delta^p |zeta|. At |zeta|>=1, I1(q)<=C|q|^sigma and

    integral_0^infinity r^sigma exp[-c|zeta|^sigma r^p]dr
                                  =C |zeta|^-sigma

give C delta^p/|zeta|. Thus the multiplier is uniformly O(delta^p)
at both low and high spatial frequencies. The isolated zero frequency
has zero velocity difference. Spatial frequency cutoffs followed by
Fatou justify the estimate without claiming U_g itself is in L2(v).

Multiplying the resulting Lebesgue phase estimate by the scalar density
bound C_tau proves the required actual scalar expectation estimate.
L2 duality then gives an L2 density for the signed joint occupation
difference. On J x K, Cauchy--Schwarz contributes
sqrt(L delta^sigma |K|). Dividing by H=delta^sigma leaves precisely
delta^(1/2), not a time-erased norm or an endpoint bound.

## SJA3. Higher dimensions, stopping, and initial data

For every nonzero xi the Fourier integrand depends only on the velocity
coordinate parallel to xi, including its translated value after a jump.
Integration over the perpendicular section of |v|<=B therefore costs
at most C_d B^(d-1). Isotropy of the stable reference gives the same
I_delta bound for the parallel jump component. This proves SJO4.1 and
the stated B^((d-1)/2) factor after taking square roots.

The actual splicing follows the given law through its first velocity
exit jump after a, then attaches independent scalar increments. The
indicator of the retained interval is predictable when written with
the pre-jump state, and the exit-causing jump remains in the comparison.
If the incoming velocity is already outside the ball, the splice starts
at a. The perturbed row under this spliced law is supported at pre-jump
velocities inside the ball; after applying GQA, the second bracket factor
may therefore be bounded by the scalar phase integral restricted there.
Past exit indicators only decrease that factor.

For the quantitative error of splicing, SJO correctly adds compact
initial velocity support and a fixed upper bound T_* on the horizon.
Split jumps at B/4: the large-jump event has probability at most
C T_* B^-sigma, and the small compensated martingale's quadratic
variation is at most C T_* B^(2-sigma). The L2 maximal inequality pays
the same B^-sigma bound. Evenness removes the annular drift. Neither
large-tail moments nor an initial spatial moment enters. Multiplication
by the length L H of the observation interval gives the displayed
occupation-TV error.

Balancing B^-sigma with B^((d-1)/2)delta^(1/2) gives
B=delta^-1/(2sigma+d-1) and exponent sigma/(2sigma+d-1), exactly as
stated. In d=1 the unstopped theorem remains stronger in its initial-law
hypotheses and retains the action amplitude explicitly.

## SJA4. Scope preserved

The fixed positive scalar history supplies the phase-density bound;
the horizon L delta^sigma supplies the small resolvent multiplier;
and finite pathwise action supplies the L2 likelihood bracket. All
three are stated premises. An infinite feedback cascade need not retain
any of them uniformly at its later shells. This audit finds no mechanism
that sums SJO over such a cascade or removes the positive scalar history.

The verified new conclusion is a vanishing normalized JOINT spatial
occupation response for one small finite-action perturbation on the
stated scalar background, for arbitrary predictable feedback within
that perturbation. It does not assert unblurred endpoint control.
