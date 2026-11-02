# Audit and final deductions: exact projected-clock traces and the remaining current estimates

Date: 2026-11-02. Author: /root. Status: NO_GAP_FOUND in the stated
auxiliary theorems. The unrestricted launch target remains unresolved.

Complete proofs independently reconstructed:

- PJP `rank_projected_clock_postjump_trace.md`,
  `3eb61c90a32efa5d1acb778b856aa16cab8b3d36`.
- JGI `rank_projected_clock_jump_identification.md`,
  `ae56480adaeb9768feca05fb05a2a6b25bd2c8e1`.
- TES `direct_actual_thinning_entropy_scale.md`,
  `d35c8441677cbcadfe5b34992874b97b36b38fa1`.
- EMD `current_entropy_threshold_minty_mass_debt.md`,
  `0aeedd662db594d75d37730eaaa9f16e66bfd946`.

The complete PJP proof and JGI's decisive bounded-past-label argument
were also reconstructed during their derivation. The full-kernel
corollary below was derived independently from PJP8 and sent to the
rank author for incorporation. It distinguishes an actual limiting
clock bridge from the distinct actual source-Palm bridge.

## PCAU1. Forward stochastic freezing upgrades Portmanteau to equality

Fix h. For the ACTUAL normalized age tag U_h=hT_h and a smooth compact
phase-time test phi, F=U_h phi(t,Z_t) is adapted and cadlag. Exact tag
evolution gives a decay increment at most r N_S/h and new-source
increments controlled by a bounded predictable rate. The phase test
has uniformly bounded kinetic generator and quadratic-variation rate.
Consequently, at every actual first-path stopping time S,

`E_S |F(S+r)-F(S)|<=C_h(sqrt(r)+r)(1+N_S)`.

The weaker H6-based version with 1+|V_S| in PJP also suffices.
The crucial object is the actual tag; no posterior germ is inserted
into this forward increment estimate.

Integrating over inverse levels of any adapted increasing L2 clock
gives a uniform right-average error controlled by
`C_h sqrt(delta) E[(1+N_T)L_T]`. PCA's terminal L2 estimate pays it
uniformly for the approximating clocks and their cadlag weak limit.
For fixed delta the average is pathwise absolutely continuous; its
derivative and endpoint values are L2 random tests. Integration by
parts therefore passes it through weak clock convergence. Sending
delta to zero proves exact convergence against the ACTUAL POSTjump
F, even though the limiting clock can jump.

Combining this with the fixed-h RCT/SCF source-layer identity, and
only then sending h to zero, upgrades the EJC/MEL upper inequalities
to equalities. In particular `m0=p theta_ann`. The equality has not
been obtained from deterministic weak Stieltjes convergence alone.

## PCAU2. The entire entrance kernel is an actual limiting-clock bridge

Let A be the age-label source and B the source whose projected clock
is C^B. Disintegrate the finite positive measure

`E int delta_(t,Z_t) L_t^A(da,dw) dC_t^B`

against `nu_(C^B)=beta_B`, where L_t^A is the ACTUAL postvalue of the
past age--mark point measure. Its mass is bounded by E[N_T^A C_T^B],
which is finite. Denote the resulting kernel by kappa_C^A.

PJP8, the already paid source-layer identity, and arbitrary smooth
compact phase tests give equality of the Laplace/continuous-mark
transforms of kappa_C^A and kappa_src^A for every positive rational
rate and a countable continuous mark core. Both kernels are finite
on the compact age--mark space. Uniqueness of those transforms yields

`kappa_src^A=kappa_C^A`, beta_B-almost everywhere.

Thus the entrance kernel is now represented by a concrete actual
clock bridge, including its past source ages and marks. This clock
may have jumps and is not the actual B-source count. The equality
does NOT identify it with the past bridge under actual B-source
sampling. Its zero-age part is exactly the part supplied by true A
births simultaneous with jumps of C^B.

## PCAU3. Physical clock jumps are phase functions event by event

At each actual annular event tau, choose ANY bounded F_tau-measurable
label H_tau, and condition it to barH(tau,Z_tau) under the finite
annular-event sampling measure. For every continuous intrinsic C_ell,
its exponentially weighted future tail is a future phase functional.
EOS therefore gives equal expectations after weighting that tail
by H_tau and by barH. Fubini rewrites this as equality of integrals
of the two ACTUAL exponential tags against C_ell.

Their amplitudes are bounded, so the PJP forward-increment passage
still applies. It does not require an RTP representation for a
history-dependent future source amplitude. Pass ell at fixed h, then
let h tend to zero. The result is equality of the two event-weighted
integrals of Delta C_tau. Because Delta C_tau is F_tau-measurable,
the bounded sign of its difference from its conditional phase mean
shows that the difference is zero in event-Palm L1.

The annular jump characteristic is both d beta_ann and theta beta_src.
Since beta_src=p beta_ann and PJP gives m0=p theta, this proves

`Delta C_tau=m0(tau,Z_tau)<=p(tau,Z_tau)`

at every actual annular event, almost surely. It identifies the SAME
physical jump component for every weak PCA subsequence. Its predictable
rate is at most the genuine source rate. For actual physical marks
outside the source support, the incoming graph holds by a countable
finite-band compensation argument. The source characteristic has no
mass on their postphase set; C therefore has no jumps there either.

Subtracting the identified annular jump process leaves a nonnegative
intrinsic clock whose possible jumps occur only where the physical
phase is continuous. Those remaining jumps and the value of m0 are
not eliminated by this argument.

## PCAU4. All moments and the exact source bridge decomposition

JGI's truncated convex function
`Phi_L(x)=p int_0^x min(y,L)^(p-1)dy`
has at most linear growth. The bounded future-tail transfer is legal
before any pth moment is assumed. The inequality
`min(x,L)^p<=Phi_L(x)` and Holder give

`E C_ell(T)^p<=p^p E N_I(T)^p`

after monotone removal of L and the state cap. Weak lower
semicontinuity gives the same bound for C. This improves moments,
but deterministic interval moments after the layer limit still
have the first-order count scale and do not prove continuity.

There is also an exact measure decomposition. Write J for the
annular clock component with jumps m0, and theta=m0/p. Its phase
characteristic is theta beta_src. Under its sampling, the actual
past-age kernel is the incoming ordinary kernel plus p times the
new atom at age zero and current mark: actual mark compensation
uses the deterministic feedback row and the incoming graph, and
the current source coin has probability p. If kappa_rem denotes
the conditional actual age--mark bridge of C-J, then

`kappa_src = theta [kappa_pre+p delta_(0,v-u)]
                                      +(1-theta)kappa_rem`.

This is an equality of finite kernels relative to beta_src, with
the usual irrelevant choice of kappa_rem where 1-theta=0. The
remainder has no true source-time atoms, hence no zero-age atom.
On a sector with theta=1, this gives the exact all-h formula

`g_h^src=a_h(pre)+p/h`.

Thus the annular scalar optimizer is still permitted by the proved
clock identities, and on that sector its formula is exact. This is
not an existence claim for a whole-graph law or a PDE counterexample.
Any claimed closing estimate must rule out or pay this sector, and
must also quantitatively control small ages of the remainder kernel.

## PCAU5. Thinning does not provide a new entropy contradiction

Independent further thinning by theta leaves the phase law fixed and
gives `a_h^theta=theta a_h`, with the same linearity for coherent
germs and entrance kernels. Normalizing by the source rate therefore
cancels theta exactly.

If instead the tag keeps its unit jump and the entropy is divided
by theta, psi''<=1 and actual Poisson second moments give

`E psi(theta a_h)/theta
             <=theta lambda/(4h)+theta lambda^2/2`.

The centered entropy differs only by bounded affine normalizations.
When theta is O(h), the apparently favorable O(1/h) scalar current
therefore accompanies a uniformly bounded entropy. The proposed
diagonal has removed the required divergence. For fixed theta the
carrier argument retains its usual scope; it is not uniform along
this vanishing-thinning diagonal.

## PCAU6. The exact chart-lift term still needing an estimate

EMD first convolves the GENUINE FPE physical current, then pushes
it through the smooth old Minty map. This order makes both posterior
copies live at the same observed position. Directly testing two
unsmoothed positions after that map would leave another error.

The Hessian multiplication and posterior symmetrization give exactly
the four terms in EMD4. The first component has two extra W^2
terms; both are retained. Threshold integration pays the
tag-average straddling term by another factor |W|. Together with
those two quadratic terms, WCP/PWM and fixed-h reverse supremum
moments give uniform integrated mass for three of the four terms.

The remaining term is proportional to

`W (B-B') [1_(V<c)+1_(V'<c)] (-vbar,1)`.

It persists when c is above both endpoints. Its direct absolute
mass estimate therefore demands the pressure integral of
`|B-B'|/|V-V'|` with the displayed threshold and velocity factors.
There is no additional straddling interval length to supply the
missing gap. The image Jacobian cancels in integrated current mass,
so it does not repair this issue. The individual pushed boundaries
are finite, but uniform current mass or a proved signed cancellation
is still absent.

This identifies a concrete alternative to the infinite-small-jump
dissipation estimate. FPE's physical normality, AGT's value traces,
and QEV's q-degenerate energy alone do not supply it. No complete
candidate proof of the original Holder estimate has emerged.


## Final frozen-version check

At 16:22:44 UTC the complete final full-kernel and mixture corollaries
were reread in PJP blob 0a3203e99e7ad299e974b7c7f9655329772468cb
and JGI blob 1f377af301f47e885a6f62f6156351c2dd6d4069. They agree
with the independent deductions above. The separate transverse-crossing
clock calibration rules out an automatic continuity argument from
pure-jump phase dynamics alone, while explicitly failing the PCA
source-characteristic premise. See root_transverse_crossing_clock_calibration.md.
