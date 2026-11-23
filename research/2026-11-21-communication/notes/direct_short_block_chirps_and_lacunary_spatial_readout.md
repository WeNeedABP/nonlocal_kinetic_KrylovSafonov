# LCR36 — Short kinetic blocks, velocity chirps, and the CSI spatial readout test

21 November 2026. Author: `/root/direct_proof`.

**STATUS:** auxiliary consequences of the already proved PTC/GFD actual-law
estimates; independent audit requested. The short-block normalization and
the explicit CSI readout test are recorded here, not presented as a new
general spatial occupation theorem. No uniform spatial density, native
trace, or exact-target conclusion is asserted.

The proposed extension of CSI prepares a concentrated velocity lattice,
then uses phases `n x+m(t)v`, with `m'=-n`, and sawtooth resets on natural
kinetic intervals. Archive recovery is material:

- CSI, `bea4f5ad4d49885a09fdae9fb51b3c94de65084d`, supplies actual
  full-phase concentration from one fixed smooth start; its small sets
  shrink through velocity only.
- SF, `bd0978f999e45647a1b846e0b8517323978229f4`, treats a single focus
  and identifies inherited conditional velocity-phase alignment at resets
  as a remaining issue.
- CFU, `316e2ecae8f709b4aeb392beafb5d2961febe594`, already supplies the
  exact same-law Fourier resolvent for disjoint cosine bands and arbitrary
  time-dependent velocity phases. There is no need to invent a velocity
  torus law or a stationary kinetic density.
- SSL, `2ce2af72ccc25d52b785d25f0bb48de3905348af`, and SCH,
  `58f34d7791c9500987326f5bbebd7ad78efa8765`, already close sufficiently
  sparse base-B spatial frequencies, including arbitrary sawtooth clocks
  and arbitrary initial phase laws. A pre-existing velocity lattice does
  not escape their hypotheses.
- PGB, `d03ddbfbb973168b3098cf975434200fb04d8062`, already excludes
  fixed-strength repeated writing of one spatial mode throughout its
  natural kinetic window, and controls rough coefficient-weighted dense
  arithmetic packets under its velocity moment hypothesis.
- DBI, `86a4a52b2e9c1593a8ba66c8ffcd3922d463cb38`, controls the first
  interaction for arbitrary dense multifocal spectra. Its all-order
  extension remains unpaid.

## 1. A moment-free short-block chirp bound

Let `(X,V)` be any actual d-dimensional conservative kinetic law with
`X'=V`, no continuous velocity martingale, zero symmetric-truncation
drift, and full predictable increment-even stable bounds at order
`0<sigma<2`. The row may retain the complete past. Fix a positive physical
buffer `a>0`, a finite horizon T, and an interval I=[s,s+ell] in [a,T].

Let xi and b be fixed vectors, and let `eta(t)=eta_0+b t` on I. Put

    R=|xi+b|>0,       M>=max(1,sup_(t in I)|eta(t)|).

There is a structural PTC exponent beta>0, reduced if necessary, such
that for every `0<delta<=1`,

    (1/ell) integral_I |E exp(i[xi.X_t+eta(t).V_t])|^2 dt
      <=C_a {delta^beta
          +(1+ell M^sigma+ell delta^(-sigma))/(R delta ell)}.
                                                               (LCR1)

Constants depend on the fixed stable tuple and buffer, not on the actual
row, initial law, xi, b, M, ell, or any concentration inherited before I.
No initial velocity moment is used. The same assertion holds under
conditioning on an event known at the initial time, or after an honest
restart followed by the specified positive buffer.

### Proof

Take two independent copies of the (possibly initially conditioned) law
and set `Y=X^0-X^1`, `W=V^0-V^1`. Their full even stable characteristics
add in the product filtration; simultaneous jumps have probability zero.
The PTC projection theorem, with the doubled bounds, gives

    sup_c P(|e.W_t-c|<=2delta)<=C_a delta^beta,
    e=(xi+b)/R,        t in I.                         (LCR2)

Choose a smooth cutoff rho, equal to one on [-1,1] and zero outside [-2,2],
and set

    q_delta(w)=[1-rho(e.w/delta)]/(i R e.w).

It is bounded and smooth, with its removable singularity filled by zero.
For the bounded test

    F(t,y,w)=exp(i[xi.y+eta(t).w]) q_delta(w),

the deterministic derivative satisfies exactly

    (partial_t+w.grad_y)F
       =exp(i[xi.y+eta(t).w])[1-rho(e.w/delta)].        (LCR3)

This cancellation occurs before expectation, so unbounded velocities
cause no unproved first-moment requirement. Uniformly on I,

    ||exp(i eta.w)q_delta||_infinity<=C/(R delta),
    ||D_w^2(exp(i eta.w)q_delta)||_infinity
                    <=C(M+delta^-1)^2/(R delta).

Pair original velocity increments and split their integral at
`r=(M+delta^-1)^-1`. The small-increment Taylor bound and the large-mark
supremum bound give, for every actual row,

    |L_t^W(exp(i eta(t).w)q_delta)(W_t)|
       <=C(M+delta^-1)^sigma/(R delta)
       <=C(M^sigma+delta^-sigma)/(R delta).           (LCR4)

Apply the actual bounded-test semimartingale identity over I. The two
endpoint terms cost `C/(R delta)`, the collision term costs ell times
LCR4, and the omitted resonant part costs `C_a ell delta^beta` by LCR2.
Finally

    E exp(i[xi.Y_t+eta(t).W_t])
       =|E exp(i[xi.X_t+eta(t).V_t])|^2>=0.

Thus the absolute value of its time integral is exactly the integral
appearing in LCR1. Division by ell proves the assertion. Localization of
the bounded test is justified by its bounded total drift in LCR3--4,
as in GFD; no translated or differentiated physical coefficient occurs.

## 2. Natural kinetic normalization and the precise zero-mismatch exception

Assume `M>=1`, `ell` is comparable with `M^-sigma`, and
`R>=c M^(1+sigma)`. Taking
`delta=M^[-1/(1+beta)]` in LCR1 yields

    (1/ell) integral_I |E exp(i[xi.X_t+eta(t).V_t])|^2 dt
                         <=C_a M^[-beta/(1+beta)].    (LCR5)

The last term in LCR1 is of order
`M^[-(1+sigma)beta/(1+beta)]`, so is smaller than the displayed bound.
This includes both of the following genuine same-law observations:

1. A purely spatial mode `xi`, with `|xi|~M^(1+sigma)` and eta=0,
   cannot have fixed bias throughout a natural interval of length
   `M^-sigma` after a fixed positive buffer.
2. A purely velocity chirp with xi=0, `|eta|<=C M`, and
   `|eta'|~M^(1+sigma)` has the same averaged loss. An arbitrarily
   complicated velocity lattice prepared by CSI before this interval
   is still an admissible initial history and does not invalidate it.

In contrast, a freely transported focal phase has `b=-xi`, hence R=0.
LCR1 does not apply to that phase. It may indeed acquire a large bias.
Its conversion into a purely spatial readout at the focus is a different
operation. Multiplying a velocity chirp by a random, correlated focal
phase is also not permitted: it removes the mismatch in LCR3 and would
require the complete product-current terms. These explicit exceptions
are precisely why the bound is not a proof against all correlated
multifocal architectures.

The purely spatial case is a moment-free short-block consequence of
GFD, compatible with PGB5. No improvement over their best structural
exponent is claimed.

## 3. The literal IM mean-cosine witness cannot simply be moved to space

Here is a separate direct test of the IM/CSI concentration witness.
Work in d=1 on one fixed buffered time strip J. Let positive real
spatial frequencies obey `n_(j+1)>=2 n_j` and `n_1>=1`. For any Borel
time phases theta_j(t), define

    S_N(t,x)=N^-1 sum_(j=1)^N cos(n_j x+theta_j(t)).

The inherited GFD4 estimate and Cauchy--Schwarz give a structural
epsilon>0 such that, uniformly over all actual laws,

    integral_J |E exp(i k X_t)|dt<=C_J (1+|k|)^-epsilon.
                                                               (LCR6)

Indeed use the square-characteristic GFD4 exponent and divide it by
two. The time phases below require no derivatives because only the
absolute value in LCR6 is used.

Expanding the square of S_N, bounding the diagonal by one, and using
`2 cos A cos B=cos(A-B)+cos(A+B)` gives

    E integral_J |S_N(t,X_t)|^2 dt
      <=|J|/N+(C_J/N^2) sum_(i<j)
                    [(1+|n_j-n_i|)^-epsilon
                         +(1+n_j+n_i)^-epsilon]
      <=C_J/N.                                         (LCR7)

For the last step, `n_j-n_i>=n_j/2`, and
`sum_j j n_j^-epsilon<infinity` uniformly under the stated lacunarity
and lower starting frequency. Therefore, for each fixed c>0,

    E integral_J 1_{S_N(t,X_t)>c}dt<=C_J/(N c^2).       (LCR8)

IM obtains positive velocity mass on its analogous mean-cosine set.
The same literal mean-cosine readout in space, even with arbitrary
deterministic retiming phases and any actual coefficient correlations,
has vanishing occupation by LCR8. Thus an extension of CSI to spatial
occupation must change the readout as well as the row. A nonlinear
decoder with individually vanishing Fourier correlations, or a dense
nonlacunary collective architecture, is not excluded by LCR8.

## 4. What remains executable

The exact Fourier resolvent is already available in CFU. A genuinely new
extension needs a paid all-order estimate for dense frequency words, or
an actual construction that retains a collective spatial code while
evading LCR5 and LCR8. Merely assuming that the velocity marginal has
large entropy or high peaks does not supply the necessary correlated
phase transfer.

The suggested elliptic forecast `X_t+(T-t)V_t` is valid, but its row may
retain the hidden velocity/history. Elliptic terminal concentration and
separate tag controls can produce mutually singular receiving laws;
there is no generic overlap conclusion from fresh forecast density alone.
Any use for the target must preserve the common native fields and their
actual receiving-height/source budget.

Exact proof inputs: PTC `b2e48bd3e2adf15c23fc469d1f9b6860b004ccca`
and GFD `efcc403996c11ec64ed7254e4ba93ea088fe686f`, both reread in full
for this note. The authoritative mathematical target remains unchanged.
