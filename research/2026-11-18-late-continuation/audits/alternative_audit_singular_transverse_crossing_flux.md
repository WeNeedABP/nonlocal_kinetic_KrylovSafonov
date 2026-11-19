# Independent audit of the singular transverse crossing flux

Date: 2026-11-18 UTC. Auditor: `/root/alternative`.
Target: **CFS31 v1**,
`../notes/communication_singular_transverse_crossing_flux.md`,
frozen blob `75d6a6af54c88be020b046ddbe47b5825607b126`.
Verdict: **NO_GAP_FOUND in the crossing construction, its singular
joint flux, and the finite-law failure of uniform integrability.**
The exact classical target and the same-native-field payment remain open.

Read the complete candidate, RLO
(`26b7c0f7d7e7a2b22dad4939a4993b34905bcac7`) and its independent
audit (`6f1cf3bb35acf7cdc4b44db7360d76c249148915`), and the later
finite-shell phase-occupation scope note PVO
(`741a402823f80794aa585c59a676a1a902fc6923`). The underlying nonkinetic
invariant-law construction is imported as RLO's exact audited input;
it is not re-certified here from its separate Fourier construction.

## 1. The entrance and retained experiment are actual

Only the first, unglued RLO law is required. Its pathwise zero occupation
outside one periodic null carrier holds on the entire half-line.
Multiplication by the bounded initial density `P g(W0)` preserves all
its martingale identities and that pathwise property. The boost shifts
the row and carrier but leaves all structural bounds and evenness intact.

The independent smooth starting distance Y is legitimate because the
row depends only on velocity. With `X=-Y+integral V`, the physical
kinetic identity is exact. The same velocity path can be used for all
values of Y; no rough position-dependent future is being differentiated.

The retained probability `J_tau=chi(sup_(s<=tau)|V_s-V0|)` is measurable
at the own first crossing. If it is positive, all preceding velocities
are in the fixed positive band, so the first crossing is transverse,
position stays between `-b` and zero, and its time is at least `a/v_+`.
The whole-path quiet event has probability at least `3/4`, guarantees
every admitted Y crosses before H, and has `J_tau=1`. Thus the claimed
fixed compact retention and positive total mass hold for this law and
uniformly for its finite-shell approximations.

## 2. Coarea identifies precisely the singular observed variable

For each velocity path, before its running excursion reaches two,
`A(t)=integral_0^t V` is absolutely continuous and strictly increasing.
After that time J is identically zero. Changing variables `Y=A(t)`
on this monotone portion therefore gives exactly

    integral F dnu
      = E integral_0^H J_t varphi(A_t) V_t F(t,V_t) dt.

The cutoff endpoint has weight zero. The countable velocity jump times
produce only countably many crossing levels for that fixed path; their
independent smooth Y mass is zero. Hence using the actual receiving
`V_tau`, instead of its left value at one of those levels, creates no
additional term. Nonnegative Tonelli proves the identity for Borel F.

The right side gives zero mass to `v` outside the periodic null carrier,
while its total mass is at least `3/4`. This proves pure singularity of
the joint time--velocity flux. On the other hand its time density is
bounded by `v_+ ||varphi||_infinity`. These conclusions are compatible:
the missing absolute continuity is in velocity, not time.

## 3. The Haar-reset approximations have the same fixed smooth source

RLO takes joint real-velocity/flag path limits before shifting at the
first true flag flip. On the finite laws the same shift, followed by
integer-period recentering, produces the unique Haar-entrance velocity
law by their finite-proposal strong Markov property and periodicity.

Under joint Skorokhod convergence the first isolated discrete flag flip
is aligned with its finite-law counterparts. The real receiving values
at that joint jump converge to the post-jump receiving value. The
integer recentering is continuous almost surely because the modulo-P
receiver is Haar and does not lie at an integer multiple of P.
The exponential tail of the first flip controls random time shifts
outside any fixed horizon. The actual absolutely continuous jump clock
rules out a fixed jump at the deterministic end of each shifted horizon.
These facts justify the asserted subsequential convergence of the
shifted real paths; no strong Markov property is assigned to the limit.

The initial tilt is a bounded continuous function after extending g
by zero off its compact support in `(0,P)`, so it preserves this path
convergence and gives the same smooth compact entrance to every law.
The common boost and independent Y then preserve convergence as well.

## 4. Passage of the crossing formula and the UI contradiction

It is advantageous to pass the coarea functional rather than the
first-hitting functional itself. On a convergent Skorokhod path sequence,
the velocities converge at almost every time and have bounded ranges;
their time integrals converge uniformly. The running excursions converge
at the continuity times of their nondecreasing paths, hence almost
everywhere. Continuity of chi and varphi gives pointwise convergence
of the coarea integrand for continuous test F. Its absolute value is
uniformly bounded by `v_+ ||varphi||_infinity ||F||_infinity`, because
J is zero outside the fixed velocity band. Dominated convergence
proves `nu_N=>nu` on the fixed compact rectangle.

Each finite law preserves absolute continuity of its initial velocity
density. Between finitely many proposal times the remaining additive
Levy motion convolves the density. At a proposal, conditioning on its
mark, acceptance or rejection multiplies by a bounded state probability
and then translates or retains the state, all preserving absolute
continuity. Iteration and the countable sum over finite proposal counts
prove the deterministic-time claim. The coarea formula then proves
absolute continuity of each `nu_N` with respect to `dt dv`.

Uniform integrability of these densities on the common compact would
force every finite-measure weak limit to be absolutely continuous there,
contradicting the positive singular limit. Equivalently, compact pieces
of its null carrier and open-set Portmanteau give the asserted small-set
failure along arbitrarily large finite indices.

## Scope retained

The example disproves a generic uniformly integrable compact transverse
crossing-flux theorem even with smooth compact product entrances and
finite smooth velocity rows in the approximating family. It does not
give singular spatial-time occupation: the independent smooth spatial
entrance already makes that projection absolutely continuous here.
No pair of opposite native sharp labels, common sharp modulus, or native
linear source budget is constructed. A payment using those extra
same-field constraints is therefore not excluded by this audit.
