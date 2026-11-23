# BRC36 — A bounded conditional clock for the recent-jump ridge

21 November 2026 UTC. Author/reconstruction: `/root/height_particles`.
**Root supplied the explicit corrector and its intended application.**
The complete calculation below was independently reconstructed here.
Independent review by another agent is requested for the resulting note.

On an actual full even stable kinetic law, the recent-jump endpoint
ridge has bounded conditional speed occupation on a fixed terminal
strip. A bounded potential therefore supplies its exact negative source
without any sending-height thinning or observer-cap dependence. With
exponential weight exp(-theta U), scaling this potential by 1/theta
keeps its coarse/fine distortion independent of theta.

Only the ridge clock declared below is paid. This does not yet cover
every part of the enlarged observer's complete copy current.

## 1. Actual physical law and normalized clock

Let the actual relative pair satisfy

    dD_t=W_t dt,
    velocity jump compensator k_t(w)|w|^(-d-sigma)dw dt,
    0<lambda_*<=k_t(w)=k_t(-w)<=Lambda_*<infinity,  0<sigma<2.

There is no additional physical continuous martingale or velocity
drift. The row may depend predictably on the entire actual augmented
past. All statements are on this unchanged conservative physical law.
For the native independent pair lambda_*=2lambda and Lambda_*=2Lambda.

Fix terminal T. Put h=T-t, alpha=1+1/sigma, beta=1/sigma, and

    X=D/h^alpha,     V=W/h^beta,
    tau=log(1/h),    dt=h d tau.                    (B1)

On every positive h floor the exact normalized process has drift

    dX/dtau=alpha X+V,
    dV/dtau=beta V + normalized jumps.              (B2)

The normalized jump variable is zeta=w/h^beta. Its compensator per
d tau is k_t(h^beta zeta)|zeta|^(-d-sigma)d zeta d tau, since
h h^(-beta sigma)=1. It remains even and has the same bounds. In
particular no row scaling or extra drift is discarded in B2.

Fix L>0. Choose a structural r0>=1 sufficiently large compared with
alpha L, and set R0=sqrt(d) r0. The physical ridge clock is

    a_t=|W_t|/h^alpha
             1_(|D_t|<=L h^alpha, |W_t|>=R0 h^beta).
                                                               (B3)

Use predictable left limits for its compensator interpretation. Its
integral is exactly

    int a_t dt=int |V|1_(|X|<=L,|V|>=R0)d tau.       (B4)

## 2. The bounded scalar corrector

Choose a smooth bounded nondecreasing phi on the real line with

    phi'>=1 on [-L,L],
    phi'>=0,   supp phi' subset [-2L,2L].            (B5)

It may have range [0,C L]. Set

    chi(v)=v/sqrt(r0^2+v^2),
    psi(x,v)=phi(x)chi(v).                          (B6)

The sign-changing chi is essential: v chi(v)>=0 for BOTH velocity
directions. No nonnegative corrector is needed for the bounded Dynkin
estimate; the future potential constructed later is nonnegative.

In one dimension, the normalized transport generator gives

    [(alpha x+v)partial_x+beta v partial_v]psi
       =(alpha x+v)phi'(x)chi(v)+beta phi(x)v chi'(v).
                                                               (B7)

If |v|>=r0 and r0>=8alpha L, the first term is at least
c |v|phi'(x) wherever phi' is nonzero. If |v|<r0, its negative part
is bounded by a constant times 1_(|v|<r0), since v chi(v)>=0 and
|x|<=2L on the derivative support. Also

    chi'(v)=r0^2/(r0^2+v^2)^(3/2),
    |v chi'(v)|<=C <v/r0>^(-sigma),                 (B8)

because it is bounded near zero and decays like |v/r0|^(-2) at
infinity, while sigma<2. Thus all potentially negative transport
terms are controlled by the soft velocity function in B8.

## 3. The FULL stable generator of chi

For every one-dimensional even row bounded by Lambda_1,

    |L_k chi(v)|<=C Lambda_1 r0^(-sigma)
                                      <v/r0>^(-sigma). (B9)

For |v|<=2r0 this follows by scaling and the bounded second derivative
of chi_1, pairing marks smaller than r0 and bounding the remaining
finite tail by the range of chi. For |v|>2r0, split at |w|=|v|/2.
On the small-mark portion,

    |chi(v+w)+chi(v-w)-2chi(v)|
                       <=C r0^2 |v|^(-4)|w|^2.

Its full stable integral is at most
C r0^2 |v|^(-2-sigma)<=C |v|^(-sigma). The large marks are bounded
by the range of chi and have total stable mass at most C |v|^(-sigma).
This proves B9 without removing far marks or assuming a velocity moment.

Combining B7--B9 gives the pointwise normalized generator bound

    G psi(x,v)>=c |v|1_(|x|<=L,|v|>=r0)
                           -C_L <v/r0>^(-sigma).    (B10)

The constants retain sigma, r0, L and the row upper bound, but not an
observer cap, sending height, or elapsed starting time.

## 4. All dimensions by coordinate projections

Set

    Psi(X,V)=sum_(j=1)^d phi(X_j)chi(V_j).           (B11)

For a test of V_j only, integrating the original d-dimensional row over
the other coordinates gives an actual one-dimensional predictable row
between structural positive constants times lambda_* and Lambda_*.
The change w_perp=|w_j|z_perp gives its |w_j|^(-1-sigma) form. Replacing
w_j by -w_j and w_perp by -w_perp proves its increment evenness.

Apply B10 to every coordinate. If |X|<=L and |V|>=sqrt(d)r0, at least
one coordinate has |V_j|>=r0, and the sum of those eligible absolute
components is at least |V|/sqrt(d). Therefore

    G Psi(X,V)>=c_d |V|1_(|X|<=L,|V|>=R0)
                       -C_L sum_j <V_j/r0>^(-sigma). (B12)

No angular differentiability or vector-direction corrector is used.
In particular the proof introduces no uncontrolled derivative of
V/|V| at a spatially remote point.

## 5. The error is an actual projected diagonal clock

At every honest physical stopping start S<T, the projected TPD/DCP
estimate gives

    E_S int_S^T h^(-1)
           <W_j/(r0 h^(1/sigma))>^(-sigma)dt
                         <=C_(r0)<infinity.        (B13)

The proof can be written explicitly. Let b0>0 be a projected TPD
terminal-ball exponent, chosen below sigma. Conditional soft-ball
summation bounds the expectation of the bracket at time t by

    C min(1,r0^b0[(T-t)/(t-S)]^(b0/sigma)).

Writing u=(t-S)/(T-S), the time integral is at most

    C int_0^1 (1-u)^(-1)
          min(1,r0^b0[(1-u)/u]^(b0/sigma))du.

Split at u=r0^sigma/(1+r0^sigma). The first part is
log(1+r0^sigma); the second is bounded by a structural constant after
the displayed power is integrated. This proves B13, for example with
C_(r0)<=C[1+log(1+r0)]. All bounds are conditional on the actual
augmented past; no velocity law is replaced by an additive reference.

## 6. Bounded stopped occupation and the terminal limit

Apply Dynkin to the bounded Psi on a positive h floor and before a
large physical phase stop. Its true exit value is retained and bounded
by ||Psi||. B12 and the stopped version of B13 yield

    E_S int_S^(T-epsilon) a_t dt
       <=c_d^(-1)[2||Psi||+C_L d C_(r0)]
       =:K_ridge<infinity.                         (B14)

To justify the passage when sigma<=1, localize before a large velocity
excursion first. No finite first velocity moment is inserted in Dynkin.
The negative generator part is dominated by the integrable B13 clock,
and the positive clock is nonnegative. Fatou removes the phase stop;
monotone convergence then sends the age floor epsilon to zero.
Conditional versions follow by testing against events at S. Thus

    E_S int_S^T a_t dt<=K_ridge                     (B15)

for EVERY honest bounded starting stop, uniformly in its actual phase
and height. In particular the terminal accumulated clock is finite
almost surely. The limiting terminal corrector itself need not have a
limit; only its bounded endpoint contribution is used. No terminal face
has been set equal to zero in the Dynkin calculation.

## 7. A bounded original-law ridge potential

Define on the ONE fixed terminal interval

    P_ridge,t=E_t int_t^T a_s ds.                   (B16)

B15 gives 0<=P_ridge<=K_ridge. It has the ordinary cadlag class-D
potential version

    dP_ridge=dM-a_t dt,       P_ridge,T=0.           (B17)

The terminal value zero belongs to this conditional potential, not to
the unrelated corrector Psi. The potential is adapted to the actual
pair history and uses its actual future; no deterministic-scale resets
or new selected receivers occur.

If the original native pair height has source at most 2A and theta>0,
choose a fixed gamma>=0 and set

    U=S+(gamma/theta)P_ridge.                       (B18)

Then U>=S, its native traces survive, its true post-values remain in
all original physical remainders, and

    dU<=[2A-(gamma/theta)a_t]dt+dM,
    exp(-theta U)=exp(-theta S)exp(-gamma P_ridge),
    e^(-gamma K_ridge)exp(-theta S)
                         <=exp(-theta U)<=exp(-theta S). (B19)

The exponential current has the positive source
gamma a_t exp(-theta U)K_test. Thus if a precisely identified part of
the complete copy current is bounded pointwise by a structural multiple
of this ridge clock times the same sending weighted kernel, gamma can
pay it. The coarse loss is the fixed factor e^(-gamma K_ridge),
independent of theta and of the observer cap.

## 8. Exact remaining scope

This proves B3's compact-position normalized ridge clock. It does not
by itself prove a global bound for B_h^C K_h^C/K_h^C. Intermediate
position-to-velocity ratios, other cone boundaries, and the far capped
tail retain their actual current terms until separately estimated.
RDC's declared endpoint ridge with |X|<=L fits B3 after a fixed lower
velocity threshold, while its bounded-velocity remainder costs C/h.

If the physical law has only a pre-exit native construction, B15 may be
used on that honest stopped clock with its actual bounded corrector
face. Any claim about a continued potential or native trace after the
exit must retain the corresponding original full-law/extension premise.
No same-time spatial communication or target regularity conclusion is
asserted before the complete copy decomposition is paid.

## Exact sources and provenance

* Root supplied B5--B12 and the idea of paying the decaying error by
  DCP; the present author independently reconstructed the projection,
  normalized row, full-tail estimate, optional limits and potential.
* DCP36, `particle_fixed_centre_diagonal_receiving_clock_and_potential.md`,
  `0aaec6250a661941ad25659646083c50f81902da`, supplies the stopping
  soft-clock interface and its exact TPD26 antecedent.
* TPD26, `../../2026-11-16-evening-continuation/notes/root_explicit_actual_terminal_power_and_near_constant_dimension.md`,
  `6e9e5d8091c7a8ab3eb21ec18915d0580f7ef630`, with independent audit
  `721f8252bd7cdc40aab6b7a7a0fb32ac1fce6b46`.
* PMR36, `particle_pair_height_midpoint_receiver_source.md`,
  `696e3cf6b250f9253415e7c236845b269fcbb450`, supplies the original
  relative full even row on the independent pair.
* RDC36, `current_large_cap_endpoint_ridge_and_offcone_copy_activity.md`,
  `6eeabb1a2b18628e27982db2aab622396c3eac35`, motivates the precise
  endpoint clock; the full note was read before this reconstruction.

Fixed authorized research window: 2026-11-21 07:31:32--17:31:32 UTC.
