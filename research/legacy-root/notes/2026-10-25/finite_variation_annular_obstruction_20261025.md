# Finite variation, even martingales, and one annular reset do not imply projected UI

Date: 2026-10-25. Author: `/root/uniform_switching`.

**Complete auxiliary candidate, author checked; independent review requested.**
This is not a counterexample to the target. It omits the full all-scale lower
ellipticity bound. It tests a more specific proposed shortcut in dimension one
and `0<sigma<1`: retain one genuine independent annular reset channel, the
stable upper bound, increment evenness, zero velocity drift, and the small
total variation of the remaining noise, and deduce projected spacetime uniform
integrability. All those retained properties hold below, but the deduction is
false. The construction uses finite-cutoff, continuous-density jump kernels,
not atomic jump controls, singular process limits, or anticipated jump times.

## FVA1. Statement

Fix `0<sigma<1`. There are constants `Lambda_0<infinity`, `c_0>0`, a fixed
initial probability density supported in `[-1/10,1/10]^2`, and measurable even
increment kernels `K_h(t,x,v,w)`, for arbitrarily small h>0, such that:

1. `0<=K_h<=Lambda_0 |w|^(-1-sigma)` everywhere, and
   `K_h>=c_0 |w|^(-1-sigma)` on `1<|w|<2` at every base point.
2. Each actual process `dX=Vdt`, `dV=dJ` has a finite state-independent proposal
   rate on `[0,4]`. Its velocity is an integrable martingale of finite variation.
3. Write `K_h=j+R_h`, where
   `j(w)=c_0 |w|^(-1-sigma)1_{1<|w|<2}` is an independent persistent channel.
   The expected total variation of the R_h increments on `[0,4]` tends to zero.
4. There are deterministic Borel sets `E_h subset [3,4]times[-20,20]` with
   `|E_h|->0` but

       E int_3^4 1_{E_h}(t,X_t)dt >=p_0>0

   uniformly in h.

Thus even a genuine annular reset plus a vanishing-BV, zero-drift perturbation
does not give projected spacetime UI. The constants may depend on sigma; all
are independent of h. The missing all-scale lower bound is essential to the
scope of this diagnostic.

## FVA2. A continuous-density symmetric grid quantizer

Choose a relative width `a in (0,1/4)` so small that

    m = (1/2)[a^sigma/(1+sigma)+(2+a)^sigma] < 1.          (FVA2.1)

This is possible because the right side tends to `2^(sigma-1)<1` as a->0.
For D!=0 set

    Q_D(z) = |D|^(-1-sigma)/(4a)
             [1_{|z-D|<a|D|}+1_{|z+D|<a|D|}].          (FVA2.2)

The density is even, has total rate `|D|^(-sigma)`, and satisfies

    Q_D(z) <= (1+a)^(1+sigma)/(4a) |z|^(-1-sigma).      (FVA2.3)

At an event, the increment is equally likely to be near D or -D, uniformly
within relative width a. Its conditional mean is zero. For a lattice spacing
l, let `D_l(y)=y-l round(y/l)`, with any fixed measurable convention at ties.
Its magnitude is the distance to lZ. The new distance after a jump obeys

    E[|D_l(y+Z)|^sigma | y] <= m |D_l(y)|^sigma.       (FVA2.4)

Indeed retaining the old nearest lattice point gives an upper bound for the
new distance. The near-reset channel then has multiplier |U|, with U uniform
on [-a,a], and the other has multiplier |2+U|. Their sigma moments are bounded
by the two terms in (FVA2.1).

Fix a positive capture tolerance epsilon<l/4. Use Q_(D_l(y)) whenever
`|D_l(y)|>epsilon` and set it to zero inside that band. All rates are now
bounded by epsilon^(-sigma). Let tau be the first entrance into the band,
starting at distance d<=l/2. Summing the active jump-chain moment estimate
(FVA2.4), and then its exponential holding times, gives

    E tau <= d^sigma/(1-m),
    E TV(Y;[0,tau]) <= C_sigma l^(1-sigma)d^sigma.      (FVA2.5)

For the second bound, each jump has magnitude at most `(1+a)|D|`, and before
capture `|D|<=l/2`, hence `|D|<= (l/2)^(1-sigma)|D|^sigma`. These bounds are
uniform in epsilon. To justify finiteness without an explosion argument, first
sum through N jumps. The active moments have geometric bound `m^n d^sigma`.
Monotone convergence bounds the total expected holding time. Since the rate is
bounded, infinitely many events cannot accumulate in finite time; therefore
capture occurs in finite time almost surely, and the displayed estimates pass
to the full stopped path.

A local version is useful. While a fixed target lattice point W remains the
nearest one, stop also on first reaching `|Y-W|>=Lh`, with `Lh<l/4`. From
`|Y_0-W|<=Mh<Lh`, (FVA2.4), optional stopping of the nonnegative discrete
supermartingale `|Y-W|^sigma`, and the same holding-time sum give

    P(exit before capture) <= (M/L)^sigma,
    E tau_stop <= C_sigma M^sigma h^sigma,
    E TV(Y;[0,tau_stop]) <= C_sigma L^(1-sigma)M^sigma h. (FVA2.6)

An exit jump has magnitude at most `(1+a)Lh`, and its final distance is at most
`(2+a)Lh`; choosing this smaller than l/2 keeps W nearest through the stop.
The kernel can be set to zero outside the active annulus
`epsilon<|D_l(y)|<Lh`, so no memory of the first exit is needed on these paths.

## FVA3. Three nonanticipating quantization windows

Take

    k=h^(sigma/2),      epsilon=h^(2+sigma),      T=3.

Constants M,L,A,M_3 below are fixed in that order, depending only on sigma.
All inequalities concerning small h are imposed after those constants are set.
The micro-kernel R_h is zero except on the following disjoint windows.

**Window 1, `[1/4,3/4]`: velocity to the coarse lattice.** Set

    R_h(t,x,v,w)=Q_(D_k(v))(w) 1_{|D_k(v)|>epsilon}.

By (FVA2.5), its capture time has mean at most C k^sigma and its expected
total variation before capture is at most Ck. Thus with probability tending
to one it captures before the window ends and its total variation is <=1/4.
On this event fix, only for the proof, the lattice point `W in kZ` with
`|V-W|<=epsilon`. The kernel itself has no stored label.

**Window 2, `[1,2]`: focal phase to the fine lattice.** Define

    P_t=X_t+(3-t)V_t,       c(t)=3-t in [1,2].

Free kinetic transport leaves P exactly constant. Put

    R_h(t,x,v,w)= c(t) Q_(D_h(x+c(t)v))(c(t)w)
                    1_{|D_h(x+c(t)v)|>epsilon}.         (FVA3.1)

The phase increment z=c(t)w has exactly the quantizer density Q_D, with no
transport drift. Hence its mean capture time is at most C h^sigma and its
expected total phase variation at most Ch. Velocity variation is no greater,
since c(t)>=1. Choose M sufficiently large. Uniformly in the incoming state,
with probability at least `1-C/M-C h^sigma`, this window captures a phase
`P in hZ+[-epsilon,epsilon]` and has velocity variation <=Mh. On the success
of both windows, `|V-W|<=2Mh` for small h. Since h/k->0, W is still the nearest
k-lattice point. P remains unchanged under free transport until window3.

**Window 3, `[3-Ah^sigma,3]`: late restoration of the coarse velocity.** Here

    R_h(t,x,v,w)=Q_(D_k(v))(w)
                    1_{epsilon<|D_k(v)|<Lh}.            (FVA3.2)

Take L sufficiently large relative to 2M so that the exit probability in
(FVA2.6) is <=1/16. Take A sufficiently large that the probability that its
capture-or-exit time exceeds A h^sigma is <=1/16. Finally take M_3 sufficiently
large that its total variation exceeds M_3h with probability at most1/16.
All these choices follow directly from (FVA2.6) and Markov's inequality.
For h sufficiently small, `(2+a)Lh<k/2` and `Ah^sigma<1/2`; thus W remains the
nearest lattice point throughout this stopped calculation and the windows
are disjoint. Conditional on the successes before this window, its probability
of capture before T, without exit and with variation <=M_3h, is at least13/16.

No prospective event time is supplied to the policy. The late window has a
deterministic start; its jumps occur at their ordinary state-dependent
exponential clocks. The factor `3-t` in window2 is a deterministic focal
coefficient, not an anticipated random time.

On the combined success event,

    dist(V_3,kZ)<=epsilon,
    dist(X_3,hZ)<=epsilon+A M_3 h^(1+sigma).            (FVA3.3)

The second assertion follows from the exact jump identity `dP=(3-t)dV` and
the pathwise bound `|P_3-P_(3-Ah^sigma)|<=Ah^sigma TV(V;window3)`.
The proofs use actual stopping estimates, including all failure histories and
overshoots; none of these histories are removed from the process definition.

## FVA4. Add an independent annular reset without losing the concentration

Set `K_h=j+R_h` with j as in FVA1, and start from the fixed uniform density on
`[-1/10,1/10]^2`. The j proposals are an independent Poisson process of rate

    q=int j(w)dw>0.

Let E_ann be the event that exactly one j jump occurs in `[0,1/4]`, that its
mark is positive, and that there are no other j jumps in `[0,4]`. Its probability
is `(q/8) exp(-4q)>0`, independent of h. Conditional on its full time and mark,
the estimates in FVA3 apply unchanged and uniformly: all micro randomness is
fresh, and the state at time1/4 lies in a fixed compact set. This conditioning
is only a proof device; K_h has no dependence on a future annular event.

Choose M so that the window2 variation failure probability is <=1/16, and then
choose L,A,M_3 as above. For sufficiently small h, window1's total failure
probability is <=1/8, and window2's time failure probability <=1/16. A union
bound and the conditional window3 estimates show that the combined success
event G_h, including E_ann, has probability at least a constant p_0>0.

On G_h all velocities and positions remain in a fixed compact box, which may
be taken with velocity radius3 and spatial radius20 after reducing h. In
particular the lattice points in (FVA3.3) can be taken with `|mh|<=20` and
`|nk|<=3`. R_h is zero on `[3,4]`, and E_ann excludes further j jumps. Therefore
for every t in [3,4],

    |X_t-mh-(t-3)nk| <= C_* h^(1+sigma),              (FVA4.1)

where C_* is independent of h. Define E_h to be the union of these strips
over the indicated lattice points, intersected with `[3,4]times[-20,20]`.
There are at most C/(hk) strips, each of area at most C h^(1+sigma). Consequently

    |E_h| <= C h^sigma/k = C h^(sigma/2) ->0,
    E int_3^4 1_(E_h)(t,X_t)dt >=P(G_h)>=p_0.          (FVA4.2)

This proves the concentration assertion from one fixed bounded initial density.

## FVA5. Verification of every retained stochastic hypothesis

Each R_h is even in w. In window2, (FVA2.3) gives the same upper stable bound
multiplied by `c(t)^(-sigma)<=1`; the other windows have the bound directly.
Adding j changes only the fixed upper constant. Since the active distance is
always greater than epsilon and c(t)<=2, every micro jump has magnitude at least
`(1-a)epsilon/2`. Thus one fixed finite upper proposal process, depending on h,
realizes all the windows and their arbitrary measurable state dependence.
This supplies an ordinary actual process with no limiting-process premise.

All micro jumps have magnitude at most Ck: window1 has distance <=k/2,
window2 phase distance <=h/2 and c(t)>=1, and window3 distance <Lh. Hence

    sup_(t,x,v) int |w| R_h(t,x,v,w)dw <= C k^(1-sigma),
    E sum_(t<=4, micro jumps) |Delta V_t| <= C k^(1-sigma) ->0. (FVA5.1)

The same upper stable bound gives, for each r>0, the usual small-jump BV bound
`int_{|w|<=r}|w|K_h dw <= C r^(1-sigma)`. The independent annular component has
finite first jump moment. Therefore the whole velocity has integrable total
variation on `[0,4]`. Its compensated drift vanishes pointwise by evenness,
and all jumps are bounded, so V is a true martingale. In particular there is
no inserted transport drift or unbalanced steering force.

The densities in w are piecewise constant on intervals away from zero; no atoms
are used. They need not be continuous at interval endpoints, which is allowed
for measurable kernels. The target's lower bound fails on most increments and
below the micro cutoff. This is the only diffusion hypothesis being omitted,
and is a material omission: the argument is not a full-class counterexample.

## Consequence for the finite-variation route

FVA1–FVA5 show that an annular reset cannot be promoted to projected spacetime
UI solely through the small BV norm of its future even-martingale perturbation.
The future may perform successively finer velocity and focal-phase
quantizations, and even its expected total variation can tend to zero. The
continuous-density and finite-cutoff realization remove two possible artificial
features of an atomic or anticipating quantization example.

Any positive use of sigma<1 must retain a quantitative consequence of the
lower bound at every small scale, or some equivalent constraint that excludes
this construction. No all-scale exclusion or target estimate is established here.

## Provenance

The probe was requested by root after the full-baseline coupling diagnostic.
`kinetic_trace_obstruction.md` was read in full: its warning against restricting
transport to projected singular components is respected. `averaging_probe.md`
and `sequential_focusing_cascade.md` were also read to distinguish this actual
spacetime-concentration construction from a free-transport Cantor example and
from a full-lower-bound same-kernel coupling cascade. None of those results is a
load-bearing theorem in FVA1–FVA5; all probabilistic estimates used above are
proved in the present note.
