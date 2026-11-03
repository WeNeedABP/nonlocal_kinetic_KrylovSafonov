# Independent audit of the receiver, BV-test, inactive-work and reference-block interfaces

Date: 3 November 2026. Reviewer: /root.
Verdict: NO_GAP_FOUND at the scopes below. This is mathematical review of written arguments, not formal verification. No unrestricted Holder conclusion follows.

## Frozen sources read completely

- WRC, alternative_age_weighted_receiver_cap_interface.md, 388afd56a6bba168e8c9702e777c782fc053dc0e.
- BVC, communication_bv_source_cdf_and_reduced_clock.md, 0947d39e9eff71721a0820704b5354a4c3b71f6d.
- IRL, pairing_inactive_work_reverse_remainder_ledger.md, 4fe3d8b61f9f7eda5118bafe48e7482b5731c2b6, WITH its mandatory separate-piece convention in pairing_inactive_ledger_subcurrent_convention.md, 9425375a25da81b1ce4ab9e5e6424c0b95ad8efa.
- CRB, alternative_cross_reference_block_contraction.md, 1431332ef72663a0404c282f2d0c856d685f8dbd.

The current root read also completed SFE's four-face and copy-floor remainder section, alternative_signed_fractional_source_age_current.md, 6bfbe0aa1e39929c97734233957dd037f3a72a4e. Its mathematical argument and separate audit are consistent with STT; its signed leading defect is not an absolute favorable bound.

## 1. WRC: the time flags are uniform but the POST trace is different

The birth channel is subtracted only as a MARKING from the original jumps; the residual still has lower floor lambda/2. At residual receiving events the PREage does not jump. This makes the exact receiver cancellation use the original POSTprofile and the source cap's predictable value, with no source-Palm substitution.

The tail argument is stronger than Cauchy--Schwarz on T_eta: each actual source cohort uses its original deterministic-time PREvelocity, the genuine source mark, and an upper-row conditional maximal estimate for its unchanged POSTfuture. All three have a weak sigma tail. Exponential averaging therefore proves the stated eta-uniform velocity bad mass.

For the saturated receiver cap, the seed gives lambda_B a_R eta^2. At an actual birth, the already-large-cap case uses predictable source compensation and costs lambda_B a_R T^2. In the other case, the true future cap increase must exceed 1/2; its conditional expected increment is at most a_R u. Integration of 2a_R u against eta^(-1)exp(-u/eta) gives 2a_R eta per birth, hence the stated remaining 2lambda_B a_R eta T. The calculation never compensates a future event.

Conditional Jensen at the ACTUAL receiving stops gives the weighted POST identity. The capped receiver's mass is at most two, so the pathwise weighted clock is at most 2lambda_B+2eta^(-1)N_B(T). The terminal count correlation cannot be factored. The separate forcing term is deterministic and is paid by the expected weighted receiving clock, without this inverse-age factor.

The count-cap tail is paid in TIME before dividing by the classifier threshold: each birth's integrated exponential kernel has mass at most one. WRC9 consequently has its displayed 1+n/eta factor. This is incompatible with the displayed CST diagonal, not with every possible source-sensitive argument.

The two-Poisson diagnostic is an actual marked-clock calculation: the event probability is comparable to eta^2, its first C receiving event has POSTmartingale value one, and its PRE B-age is at least exp(-1)/eta on the indicated subevent. The lower weighted trace is therefore comparable to eta. Independence used here is only the explicitly constructed constant-row channel independence. The martingale retains event history and has NOT been shown to be a deterministic classical current-state profile. The note correctly leaves that stronger profile-specific question open.

## 2. BVC: bounded variation pays steep steps, not arbitrary Borel tests

The ordinary comparison future is chosen conditionally on the actual PREhistory, independently of the actual source mark. Its endpoint has the original ordinary law. The unchanged source future need not be independent of the mark. This distinction justifies the uniform density bound 2||g||_infinity epsilon for V_ord+w near a threshold, while its difference from V_src is paid by the two actual residual maximal estimates.

Balancing epsilon with u^(p/sigma)epsilon^(-p) gives exponent p/[sigma(1+p)]. The spatial threshold balance gives beta p/(beta+p). Positive Stieltjes integration extends both simultaneously to the bounded BV unit ball, including steep smooth approximants. It does not extend to arbitrary bounded Borel tests.

The exact linear reaction CDF is h^(-1)(B_f-A_f,h), so the reduced SIGNED cumulative clock follows. No reduction of the Jordan variation of the underlying source has been inferred. The upper-row second-difference integral for a step smoothed at epsilon is bounded by C epsilon^(-sigma). Therefore h times this compact entropy clock tends to zero along epsilon=h^a for a<1/sigma. The full cemetery mass/momentum completion still retains its own source costs.

The limiting CDF's time modulus uses ordinary velocity concentration and the true increment bound; spatial concentration pays its x modulus. The constants are uniform over bounded BV tests. The entire-arc estimate then uses the SAME physical oscillation majorant for every test, allowing the supremum before integration. Jensen is applied with cohort mass O(1/h) and total integrated physical motion O(1). This certifies BVC14 even for h-dependent smooth BV tests in one fixed retained plateau and one fixed chart. It supplies no derivative trace or growing-variation test estimate.

## 3. IRL: source signs and separate-piece conventions

PCW's source decomposition A+S+P applies to every nonnegative compact entropy which vanishes at the cemeteries. The time-AC source part A is absolutely continuous with respect to the active time current; fixed-h time-density truncation is essential here. The only time-singular term S is the negative reverse-source cumulative product. Thus positive inactive work is bounded by |P| without a low-support assumption.

Restricting the exact signed measure identity gives inactive work=-L+P, L=-S>=0. The variation estimate and the negative-part comparison follow by the TV contraction of the Hahn-part maps. On the high side of the threshold, the ordered pair kernel is nonpositive in each ordering, so the stronger exact negative sign is correct. This cannot be read as a necessary positive activation gain.

For the linear population there is no nonlinear reverse remainder or Bregman source. All source projections are time-AC. The raw terminal path majorant selects at most one genuine future source on each side, so the inherited two-source conditional pressure argument applies without logarithmic weight restoration. This proves the h-scaled TOTAL inactive-work bound.

For a positive normal subcurrent, its fraction is specified only |T|-almost everywhere. The separate limiting L and P can cancel away from |T|. The companion convention is therefore required: use one common Borel extension, or remove their common cancellation first. Only the total work is intrinsic; the separate pieces are not automatically original stochastic cohorts. With that convention all asserted inequalities follow.

## 4. CRB: different additive centers can contract, but actual discrepancy must be paid

For an additive row the constant stable component and the remaining independent-increment noise can be split independently. The joint kinetic characteristic exponent dominates a positive multiple of |(xi,eta)|^sigma by norm equivalence for affine functions on a compact time interval. It gives a continuous density. The finite prescribed-jump/small-martingale argument gives full support. Convolving the two transported half-interval densities then makes the density strictly positive everywhere: their open dense positivity sets have a nonempty open intersection after any translation.

The residual additive noise has a uniform sub-stable supremum moment. Its probability of lying in a fixed large compact set is at least one half. Convolution with the positive constant kernel gives one common compact lower density for all normalized centers and both different deterministic rows.

After coupling that common mass identically, each unmatched marginal is a submeasure of its original endpoint law. Its p0-moment is therefore bounded without dividing by the remaining probability. The elementary inequality r^gamma<=1+(gamma/p0)r^p0 proves a strict contraction for a sufficiently small contrast-dependent gamma. Kinetic scaling at tau=r^sigma keeps the two center offsets bounded. The endpoint coupling can be lifted by standard Borel path disintegration; it is not coadapted inside the block and does not contradict NHC.

The maximal-thinning comparison also checks. Its mismatched signed marks remain even, with density exactly the coefficient discrepancy on the ORIGINAL actual history. Large marks cost E integral A times s^(-sigma), and the small-mark maximal second moment gives the same bound. Integrating this tail yields the stated moment. For the position part, integration of the velocity difference gives the exponent gamma/[sigma(1+sigma)], and both terms scale as tau^(gamma/sigma).

A deterministic additive profile selected at the block start remains an independent-increment reference. A profile selected from the future realized control does not. Likewise an affine/state-dependent reference evaluated along another history introduces an uncontrolled coefficient difference. CRB correctly treats the averaged occupation discrepancy as an EXTRA verified premise, not a consequence of arbitrary measurability. The time-dependent near-additive Holder theorem is inherited TR, not new work of this window.

## Remaining target obligation

These results sharpen legitimate interfaces and exclude several proposed shortcuts. They do not bound the original EWR signed current favorably, identify the required source-to-horizontal derivative trace, or prove actual same-field spacetime overlap. No new whole-graph, density, additive-reference or terminal-moment premise is inserted into the authoritative target.
