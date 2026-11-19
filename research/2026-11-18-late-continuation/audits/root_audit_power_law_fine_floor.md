# Root audit of the native power-law fine-floor schedule

Date: 18 November 2026. Reviewer: `/root`.

**CANDIDATE_VERSION:** NPF31 v1, `notes/native_power_law_fine_floor.md`, Git blob `d44cd255e1b42db325046ea44cac471035b684b2`.

**REVIEW_MODE_AND_ACTUAL_PROVENANCE:** separate-agent written reconstruction. The root read the complete candidate, FGH30, FNH30, RHI28, AHB and CPB v2. This is not formal verification. The inherited construction of sharp profiles and common folded laws remains a cited dependency; this audit checks the new parameter theorem under those stated interfaces.

**SCOPE_CHECKED_AND_NOT_CHECKED:** simultaneous high moments, normalized coarse risk, full-mark kernel estimate, fine risk, output padding, source, real gray/box receivers, and the order of parameter choices. The signed current criterion NPF15/FGH26 is not proved. The original unrestricted theorem is not proved.

**VERDICT: NO_GAP_FOUND in the stated auxiliary parameter theorem.**

## Reconstruction

Write L=log(1/alpha), q=cL eventually, delta=D alpha L, eta=C_M alpha L, and Z=1+eta/delta+O/delta. AHB's pathwise range estimate and a fixed beta moment give E O^k <= (C_beta alpha k)^k whenever k alpha <= beta/2. At k=2q, Minkowski gives ||Z||_(2q) <= 1+C_M/D+2C_beta c/D. Hence both normalized q moments are bounded by C alpha^(-omega(c)), with omega(c) tending to zero as c tends to zero after D,M are fixed. This uses genuine raw overshoot moments; it does not infer them from clipped moments. CPB's global cutoff bound and true exit probability supply R_j^(k alpha-beta) before taking j to infinity at fixed alpha and k.

For each initial color retain its positive submass with |W-I|<=M_0 alpha. On a fixed coarse output set both observed submasses have densities at least a structural positive constant. For any two nonnegative tail distances whose sum is at least delta-2M_0 alpha, convexity gives their normalized powered sum at least a constant times (1-2M_0 alpha/delta)^q. Since q alpha/delta=c/D, this has a positive limit. Thus growing q does not invalidate the coarse face.

The uniform full-mark bound follows by splitting normalized marks into a fixed bounded region and its complement. On the bounded region, even pairing removes the linear term, uniform logarithmic Hessians give a C|h|^2 majorant, and the inverse-power expression converges uniformly to its logarithmic counterpart. Outside, the simultaneous shift bounds C|h|^a and B L+C+2m log(1+|h|) give the integrable majorant C exp(2B/c+C)|h|^((a+sigma)/2). The tail radius may depend on B/c; the subsequent alpha threshold may also depend on it. The final upper constant can be structural because the radius is chosen before alpha tends to zero. This is a two-stage upper-bound argument and does not exchange a nonuniform limit with an infinite tail. For the folded row, the upper bound Lambda+lambda/2 is absorbed into the structural constant.

At the fine floor r_f=alpha^(sigma K), normalized observation noise at most alpha^(-K/2) gives velocity separation at most C alpha^(K/2). In the prospective-horizon chart the position separation is at most C r_f^(1+1/sigma) alpha^(-K/2); taking its kinetic power 1/(1+sigma) gives an exponent at least K/2. Thus the original same-time sharp modulus is bounded by 1-(K/2)alpha L+o(alpha L). With D=K/4 a single admissible expanded interval contains every good raw value at the output. This checks both phase coordinates, rather than only the velocity coordinate.

The actual bad-phase loss is bounded by alpha^(M beta/2-omega), using Cauchy--Schwarz and the same 2q moment. The bad-noise event is independent of the latent state, so its probability multiplies the q loss moment. This gives the stated exponential contribution and alpha^(B+(2m-2d)K/2-omega) tail. Outer Holder and padding yield exactly the three strict inequalities in NPF13.

Source cost has q/\delta=O(alpha^(-1)); multiplying the actual O(alpha^2) source and alpha^(-omega) moment gives alpha^(1-omega). Output padding costs alpha^(-(1-p)P). Every central gray receiver has zero loss. The remaining true opposite receivers have probability O(alpha); the 2q moment gives the alpha^(1/2-omega) debit. All these are costs for the complete true receiving measure. No future-conditioned jump clock is used, and no sum of fractional powers of split masses appears.

Finally set W= sigma K gamma, P=B=2W/p and M>4W/(p beta). The receiving exponent is

    1/2 - omega - W - (1-p)P
      = 1/2 - omega - (2/p-1)W.

Choosing (2/p-1)W<1/4 and then omega<1/8 makes it positive. The source exponent is larger by 1/2. Each weighted fine inequality has a positive margin once omega<W/(2p). Since D,M are already fixed when c is decreased, there is no circular parameter dependence. All choices precede alpha going to zero and the classical j limit is taken first.

## Remaining obligation and provenance

The argument pays all listed faces and errors only. It supplies no sign or small bound for the accumulated reserve-minus-dilation integral. Its final implication therefore remains conditional on NPF15, exactly as in FGH26. A smaller fine floor does not itself produce a common terminal phase component.

Complete source identities checked at use: FGH30 `e61dc208dbad20ff12859e70775cae676b2cba4b`; FNH30 `dea844896c405a7027642b6d49dd67c5190eb1f7`; RHI28 `7b8cb6108da54d0dbe763823c233e2c02f381f58`; AHB `1f03dfed40ed048469ae409ca9921d6bc36be82c`; CPB v2 `9c264371414cff9e6206dfe9c9abb6c36147c00d`.
