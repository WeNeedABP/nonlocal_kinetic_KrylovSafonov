# Independent audit of DHR35 original-height receiver restarts

20 November 2026. Auditor: /root/envelope.
**NO_GAP_FOUND within the declared auxiliary compatible-law scope.**

Audited candidate:
\`../notes/original_dyadic_original_height_receiver_restart.md\`,
exact Git blob \`fb4bc9246a2a744da7d1729876c4efb0f58e4319\`.

The candidate was read in full. RHB35 v2
\`5c8d21e68ec8ccbc3c26d4a4d81374b50ee1f844\` and AEL35
\`f21ee9266971d0be5ecd529f5aae61fdd25a1d48\` were also read in full.
HSP35 v2 \`fe42198eb3ab21c7ab8715666a791b6ec58385e8\` was already
independently audited by this auditor for its path/optional/native-trace
sections in \`envelope_audit_singular_height_paths_optional_trace.md\`,
\`f3ffe4d64f21ce46ffea69bd4ffb9679a443ccc2\`. The actual construction,
representation and coefficient-closure premises remain those of HSP and
its separate full audits; this audit does not reprove the external
superposition theorem.

## Checks reconstructed

1. **The initial product is restored by the full mixture.**
   The native outgoing measure is the original finite-channel product
   \`xi_n(ds,dx) rho(u)du\`, with its actual height and label coordinates.
   Weak-L1 tightness keeps the limiting height finite. Restricting to
   dyadic height bands does change each band's conditional velocity law,
   but summing the ORIGINAL band masses gives exactly the original product.
   No product is asserted within one band or after a positive age.

2. **The band limits and diagonal have the required order.**
   One can choose endpoints comparable to 2^m outside the countable union
   of the two limiting height marginals' atoms. Each positive-mass band
   has uniformly bounded entrance height. HSP/RTM is therefore applied
   with a genuine finite-mean original height on that fixed band.
   A diagonal over finitely many bands first is legitimate. The weak-L1
   tail bounds the omitted birth mass, so neither the total first height
   moment nor a uniform all-band finite-stage source budget is needed.

3. **Frozen birth coordinates support conditional entrance inequalities.**
   The retained tuple includes the original receiving height h, source
   time, phase, and colour. Zero generator plus square tests preserve
   that tuple. The BV right entrance can have favorable initial height
   relaxation; D7 correctly states a conditional expectation inequality.
   Increasing R in D7 gives
   \`E[H_(0+)|C]<=h\` on every finite band. It does not claim pathwise
   domination of every right-entrance realization by h.

4. **Countable mixing preserves the actual physical characteristics.**
   The band index is selected at time zero and retained in the filtration.
   The component martingale problems can therefore be summed with their
   original probabilities. Each selected row remains even and in the
   same ellipticity interval on every mark. The claim is a new compatible
   continuation, not an identification with the original parent's
   future law or an arbitrary prescribed rough coefficient.

5. **The bounded-resolvent activity budget sums without an initial
   first moment.**
   On each component,
   \`f_R(H)-Ar\` is a supermartingale and its nonnegative ordinary and
   singular losses have expectation at most its initial f_R moment plus
   AT. Tonelli sums those losses. Since f_R<=R, D10 is finite under the
   entire mixture. In particular R=1 pays the normalized height activity
   globally even if the original entrance h has infinite mean.
   The unbounded H is not declared integrable under that whole mixture.

6. **The maximal estimate and logarithm are exact.**
   The conditional finite-band maximal estimate with the D7 entrance
   bound is
   \`P(sup H>=L|C)<=min(1,(h+AT)/L)\`.
   The literal supremum convention is recovered by lower thresholds if
   the supremum is not attained. For total mass q and tail at most C/r,

       integral min(h,L) dbeta
          =integral_0^L beta{h>r}dr
          <=C[1+log(qL/C)]   when L>=C/q.

   Adding AT q and dividing by L gives D13; taking the minimum with q
   handles smaller L. C=0 is correctly separated. The resulting
   O((1+log L)/L) estimate is stronger than the log-height restart bound
   and retains the original native height scale.

7. **The exponential source sum uses bounded tests.**
   AEL's ordinary and singular exponential births are nonnegative and
   have total expectation at most 1+theta AT per unit component.
   Their sum therefore has the same bound under the normalized whole
   mixture. No exponential upper moment of H or first moment of h is
   used. The native finite-height separation remains exp(-CM), because
   D8 uses the original height rather than log(1+F).

## Scope retained

The all-time native trace is at strictly positive interior ages on the
same saved EHT sequence, with the endpoint/future-buffer convention of
HSP. Statements after conditioning hold for almost every birth tuple
or birth time in the retained birth measure, not every prescribed
exceptional time.

DHR supplies honest fresh-velocity entrances, actual full-stable
compatible descendants, and a strong original-height maximal/source
ledger. It does not supply a later convolution factor, spatial overlap,
a finite collision-density clock, or a receiving-fibre trace at a
singular crossing. None of those conclusions is used in this audit.
