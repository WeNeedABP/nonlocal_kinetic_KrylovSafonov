# Uniform sampling of actual source colors by a transverse crossing clock

Date: 2026-10-26. Author: `/root/reset_translation`.
Status: complete auxiliary candidate, self-checked; separate audit pending.

Complete input read: TSU `transverse_strip_occupation_upper_20261026.md`,
frozen `3a66307e5cc5bd112211ff340f588a51b1ae3d6c`; LCO frozen
`8db3f925876f50a5b2fa577e886c017cff45bb2d`; and the complete current PET
`pair_entropy_crossing_probe_20261026.md` (its source-color and optional-gap
interfaces only). This result concerns ORIGINAL source colors. Receiving
fiber energy at the same singular clock is not inferred.

## TCC1. The normalized strip clock has a bounded conditional potential

Use TSU's actual joint original pair in its joint filtration, with
Y=X0-X1, W=V0-V1, Y'=-W, and retained stop tau<=T. Fix nonnegative smooth
chi of compact spatial support and nonnegative smooth psi of compact
velocity support separated from zero. For l>0 define

    A_t^l=(1/l) integral_0^(t wedge tau)
                  1_(g<=r<=T) chi(Y_r/l)psi(W_(r-))dr.

The cutoffs are fixed as l varies. There is a structural B>=1 such that
for EVERY stopping time rho<=T,

    E[A_T^l-A_rho^l | F_rho] <= B.                    (TCC1.1)

Proof. Apply the exact TSU product identity after rho, using
Q_l(y)=integral_(-infinity)^y chi(z/l)dz and H(w)=psi(w)/w.
Its two endpoint products are bounded by C l, and its remaining
generator integral by C l T. The source generator and bracket bounds
are uniform conditionally on the past, including arbitrary allowed
common-jump correlations. Divide by l. If rho<g, first apply the same
bound at g wedge tau and use conditional expectation at rho. Retaining
the stop-triggering jump in the endpoint is essential. No Markov or
future-path conditioning is used.

The same proof bounds a clock beginning at any stopping time and with
any smaller terminal stopping time. It also permits a negative transverse
gate, because W H(W)=psi(W)>=0.

## TCC2. Exponential tails and a martingale embedding

Any continuous adapted increasing clock A with A_0=0 and (TCC1.1)
satisfies

    P(A_T>a) <= 2 exp[-(log 2) a/(2B)],   a>=0.       (TCC2.1)

Indeed, at the first clock passage of 2Bk, conditional Markov applied
to its remaining clock mass shows that a further increase by 2B has
conditional probability at most 1/2. Induction gives the geometric
tail on these levels and then the displayed bound. The same argument
works conditionally from a stopping time. Flat clock portions and the
terminal equality can be handled by strict passage and monotone limits.

For a square-integrable cadlag martingale M with M_0=0,

    E integral_0^T |M_r|^2 dA_r <= 4B E|M_T|^2.       (TCC2.2)

To prove this without a density bound on dA, let rho_lambda be the first
time the running absolute martingale maximum exceeds lambda. Layer cake
and clock continuity give

    E integral |M_r|^2 dA_r
      <= integral_0^infinity 2lambda
            E[1_(rho_lambda<T)(A_T-A_rho_lambda)]d lambda
      <= B E sup_(r<=T)|M_r|^2
      <= 4B E|M_T|^2.

The optional conditional potential bound is applied only at the actual
stopping time rho_lambda. A bounded initial value can be added with its
square times E A_T<=B.

For an actual source solution C_r=f(S_r,X_r,V_r), write
C_r-C_0=M_r-D_r with |D_r|<=eta T and
E|M_T|^2=E integral_0^tau Gamma_K(f)dr. Consequently

    E integral |C_r-C_0|^2 dA_r^l
        <= C B [E integral_0^tau Gamma_K(f)dr+eta^2 T^2]. (TCC2.3)

This energy payment is uniform in l and uses the original source law.

## TCC3. Full optional gaps give a uniform logarithmic linear bound

Suppose a nonnegative cadlag adapted gap Z, continued by its retained
stopped value, obeys 0<=Z<=G and

    E Z_rho <= D

for EVERY stopping time rho<=T, where 0<D<=G. Then

    E integral_0^T Z_r dA_r^l
                 <= C B D [1+log(G/D)].             (TCC3.1)

For a>0 let rho_a be the first passage of the continuous clock above a,
capped at T. The nonnegative Stieltjes change of variables gives

    E integral Z_r dA_r
       =integral_0^infinity E[Z_rho_a 1_(A_T>a)] da.

For each a the integrand is at most D by the full optional gap bound
and nonnegativity. It is also at most G P(A_T>a), bounded by TCC2.1.
Integrating the minimum of these two bounds proves TCC3.1. Values at
flat levels or at the countably many jumps of Z change only a null set
of a. If D=0, the conclusion is zero by the same minimum bound.

For LCO/PET's two original near-extremal source colors, take

    Z_r=z0(r)+1-z1(r),   G=2,   D=2delta.

For 0<delta<=1 this proves

    E integral_g^T 1_(r<tau) chi(Y_r/l)psi(W_r)
                            [z0(r)+1-z1(r)]dr
                     <= C l delta log(e/delta).     (TCC3.2)

Thus transverse source-label errors on the original near-meeting clock
cost O(delta log(e/delta)) AFTER normalization by its mass comparable
to l. No first-common-event reweighting or added control is introduced.

## TCC4. What is still missing

The theorem samples a source solution VALUE, whose martingale and full
optional-gap interfaces are available. It does not bound

    E integral Gamma_K(f)(S_r,X_r,V_r) dA_r^l

by the unweighted source energy. The conditional potential bound on A
controls values of martingales through TCC2, not arbitrary predictable
quadratic-variation densities. Nor does it make the receiving fiber
average integral H_U(u) f(S_r,X_r,u)du into a source martingale.

Accordingly the receiving collision flux in SWO/PET, and the receiving
deficits after a new common velocity mark at this singular clock, remain
separate obligations. The original LCO marked receiving deficits are
still at most delta before division by their mass. TCC supplies a
stronger source-color sampling estimate, not a target Holder theorem.
