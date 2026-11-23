# Scoped audit of DHC36: logarithmic conjugate and complete negative cost

Date: 2026-11-21 UTC. Reviewer: `/root/contact_current`.

## Exact version and independence

Reviewed in full: `../notes/particle_double_exponential_height_conjugate_and_noise_cap.md`, blob `a2bf61c777c231a1b5c5f92b8d54f568c185e086`.

**Result: NO_GAP_FOUND in the auxiliary claims of this version.** Sections 1--5's new logarithmic conjugate, paired full-row estimate, and integrated height/score calculation were independently reconstructed. The CBF scaling and copy-current calculation in Section 6 were also checked directly from the exact operator identity. The reviewer had previously independently raised the fine-noise cap in Section 7 during discussion; the review of that section is therefore a verification of a co-developed limitation, not an independent discovery of it.

Exact prior sources read in full in this lane include WTA36 `b2871c04fcbef90f07a5fa9b5b36f5c694d55e43`, its audit `a4f6b398bdf8a49065617f3e20dfb8a0f5a1cf98`, CBF32 `5a96f340370216b76984fd1ae61193d06bb373ba`, NQF32 `25eef00f7e38a093d58ed686a7d24bec6afdd986`, HLS32 `45888cc3a772c172f21c440acb256128158c01d1`, HLC32 `1ebd563ca1b228bb7b1c50e4796836dd92aada3a`, and HCE32 `d81fc9f8e3fec2a53b71ff7ac65a43e5fb45d28b`. The global Holder-score input is HHD36 `6c2c71442085f65e08840812a61c60ee935cc464`, with independent audit `3f0015fa819dc5cfb58f058dd3e896d74970be8d`; this audit uses that stated input rather than re-auditing its packet argument.

No target resolution, positive affine coercivity, or comparison defeating the actual fine observation tail is asserted here.

## 1. Exact weight and receiving minimizer

With `u=1+epsilon H`, `Q=exp(u)`, and `T(u)=int_Q^infinity exp(-s)ds/s`, the exponential-variable representation

    exp(Q)T(u)=E[(Q+E)^(-1)]

is exact. Monotonicity and Jensen give `Q<=kappa(Q)<=Q+1`. Differentiation yields

    g'=-epsilon exp(-Q)/T(1),
    g''=epsilon^2 Q exp(-Q)/T(1),
    g g''/(g')^2=Q E[(Q+E)^(-1)]>=Q/(Q+1)>1/2.

Thus the square root is convex on the complete actual receiving domain H>=0. Its ordinary and singular signs and its actual Hellinger reserve follow by the same bounded-height-coordinate passage as WTA. The source is `-A b(H)g(H)`, with `b=epsilon kappa`, not a constant multiple of g.

For the receiving minimum, differentiating the strictly convex objective gives `exp(1+epsilon Y)=Q+a` at an interior minimizer. If this falls below e, the minimum is at Y=0. Hence the displayed minimizer `1+epsilon Y=r(Q+a)` includes every branch correctly.

The integration-by-parts identity

    E psi(s+E)=psi(s)+exp(s)T(r(s))

holds above the threshold e and, by the exponential shift, also below it. Substitution therefore proves D8 exactly. The negative floor is `-1-b(H)H`, of order `-Q log Q`; it cannot be replaced by an order-Q floor. The first derivative is continuous at the threshold, and the two one-sided second derivatives are locally bounded, so the paired small-mark interpretation is legitimate for the declared smooth observation ratios.

## 2. The paired nonaffine lower estimate

For `y>=e`, take

    rho=min(y/(4|zeta|),(y/(4c))^(1/r)),

with the stated infinite-radius convention. On `|w|<=rho`, the normalized affine and remainder contributions have size at most one quarter. Both receiving arguments are positive. Their paired logarithm is

    log[(1-b_0)^2-a_0^2],
    a_0=zeta.w/y,  b_0=c|w|^r/y,

which is bounded below by `-C(b_0+a_0^2)`. Replacing a negative receiving logarithm below the threshold by psi=0 only improves this estimate. This verifies D12 even when a receiving argument crosses e.

The two radial near integrals are finite because r>sigma and sigma<2. They are bounded respectively by `C(c/y)rho^(r-sigma)` and `C|zeta|^2 y^(-2)rho^(2-sigma)`, hence by `C rho^(-sigma)`. The outer floor contributes at most `C log y rho^(-sigma)`. Finally

    rho^(-sigma)<=C[|zeta|^sigma y^(-sigma)
                         +c^(sigma/r)y^(-sigma/r)].

This proves the fixed-y lower estimate using only the upper row bound Lambda. The original even row is retained in the pairing; there is no source-receiver symmetry step. Averaging at y=Q+E uses

    E[(Q+E)^(-a)log(Q+E)]<=C_a Q^(-a)log Q,

and `kappa(Q)<=Q+1`, giving D11 with constants independent of epsilon.

The negative contributions have the displayed integrable majorant. First using finite annuli and then Fatou for any remaining positive contribution therefore gives the correct extended lower inequality. For the bounded smooth positive convolution tests in the application, the usual finite-height paired integral is ordinary finite. No independent positive and negative infinities are subtracted.

## 3. The same physical receiver and the actual conditional score

D15 is the defining receiving infimum multiplied by `g(H)B_i(z)`. Its physical receiver is exactly the original one. Minimizing over all Y>=0 is used only to obtain a lower bound; it does not change the receiving law. The auxiliary copy row is not inserted into that minimization.

The frozen-test score is a conditional average under `beta_i J_h/B_i`. Its unbounded normalized score can be passed through Jensen only at an exponent at least one. DHC's Holder choice ensures precisely that; it does not use concave Jensen in the wrong direction when sigma<1.

More explicitly, write

    a=(1-sigma)_+ +min(sigma,1)/4,
    gamma=(1-a)/2.

Then `a/(1-gamma)=2a/(1+a)<1`, while `sigma/gamma>1`. On the sending measure of mass D, Holder therefore separates the height and conditional-score factors into legal moments. The height moment gives `D L^(a/(1-gamma))`, and ordinary conditional Jensen followed by the own-noise double-exponential tail gives the score moment. Combining the powers gives exactly

    (C/h) D L^a [1+log(1+L)]^sigma.

For sigma<1, `a=1-3sigma/4`, and the logarithm is absorbed by the gap sigma/4 to yield `L^(1-sigma/2)`. For sigma>=1, a=1/4, and the logarithm is absorbed into `L^(1/2)`. Each is bounded by `L^(1-sigma/(2r))` in the declared range `r>max(1,sigma)`. The curvature term has the same upper exponent by

    Q^(1-sigma/r)log Q<=C Q^(1-sigma/(2r)).

This reconstructs D21. The dependence on epsilon is absent from these receiving constants because the dimensionless Q was retained throughout.

The physical source estimate follows from `b<=C epsilon(1+ell(H))` and `ell(H)<=log(1/w_i)` for the genuine weights `w_i=g beta_i<=1`. Its total is at most `C epsilon A D[1+log(m/D)]`, as stated. It remains a physical-time source, not a hidden inverse-age coefficient.

## 4. Exact causal copy and its self-information clock

For CBF convolution, the commutator is

    [v.grad_x,K_h*]=(L_(A_h)-L_(b_h))K_h*,
    partial_h K_h=L_(A_h)K_h.

The kernel of the left commutator is `v_noise.grad_x K_h`. Thus

    L_(b_h)K_h=partial_h K_h-v_noise.grad_x K_h

with the reflected-coordinate convention used in CBF. This checks D24's sign and its interpretation as the actual reference row, not a derivative of a freely truncated kernel.

Let `Z=(x/[c h^(1+1/sigma)],v/[c h^(1/sigma)])`. Differentiating the exact scaled density at fixed physical noise point produces

    h partial_h log K_h
       =-(d+2d/sigma)
          -(1+1/sigma) Z_x.grad_x log p_t
          -(1/sigma) Z_v.grad_v log p_t,

and

    h v_noise.grad_x log K_h=Z_v.grad_x log p_t.

HLS's logarithmic score bound therefore gives D24 immediately. The normalized bounded-jump cumulant satisfies, for a scalar tilt s, a bound of the form `C s^2 exp(M|s|)`. Choosing a logarithmic tilt proves the norm tail `C exp[-c R log(2+R)]`; a finite coordinate union is sufficient. Consequently the envelope `1+|Z|log(2+|Z|)` has an exponential moment for one positive structural coefficient.

For any original source/output base of mass m and weights `w_i=g beta_i<=1` totaling D, its normalized weighted measure has entropy at most `log(m/D)` relative to the normalized unweighted base. The exponential moment just proved gives

    sum_i int w_i[1+|Z|log(2+|Z|)]<=C D[1+log(m/D)].

This proves D25 without requiring a pointwise lower bound for the observer density or a density for the actual prior. In the complete directed balance the reference contribution is adverse: it is `-J_(b_h)(D)` for the concave Brier functional. The absolute estimate is safe for that sign. The original physical term remains the full k conjugate, as in D15; no copied-height residue has been silently dropped by replacing k with k-b_h.

## 5. Fine-noise limitation and the actual remaining comparison

The two terms in D26 must both be retained. At a native cutoff `M=k log(1/h)`, the height weight has loss `exp[-c h^(-epsilon k)]`. The bounded-jump observer's own tail at a gap of size `exp(-C_0 M)` has only the second displayed stretched exponential, with exponent `alpha-C_0 k`. The classifier argument therefore supplies at most the minimum of those two powers, optimized at `alpha epsilon/(epsilon+C_0)`.

This is a limitation of the stated fine-face estimate, not a universal lower bound for every possible risk or a claim that every sharper native estimate is impossible. The observer noise must not be discarded when epsilon is made large. A purely spatial separation, or a different metric, must have its own actual carrier justification before using the corresponding alpha.

The last structural check is also correct: the negative receiving estimates use no positive lower ellipticity. They remain valid for zero physical row. Thus they cannot by themselves supply the missing communication mechanism. A sharper use of the positive original row or a same-prior comparison paying the reference action is still required.

The audited output is a full original-law sublinear negative receiving cost with an exact source and copy ledger. It is not the target theorem. This audit is mathematical reconstruction rather than formal machine verification.
