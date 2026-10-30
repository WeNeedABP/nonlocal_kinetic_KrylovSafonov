# Bounded-velocity pressure flux, and the exact cost of killing

Date: 2026-10-30. Author: /root/matrix_pressure_trace.
Status: auxiliary derivation and an actual killed-law countertest; independent
audit requested. This does not prove or refute the unrestricted target.

Source reconstructed: `research/2026-10-29-window/root_matrix_pressure_entropy.md`,
Git blob `2cfd792ddee298a6fb368978e95f2f5f427ad6a4` (MPE).
Use its Gaussian spatial observation, of covariance `2 epsilon I`, and
its conventions for all raw and centered velocity moments.

## BPF1. The third centered flux is paid under bounded conditional support

Let `1<q<=2`, `a=q-1`, `kappa=a/2`, and

    H=p^q (det Sigma)^(-a/2).

Assume for this calculation that `p>0`, `Sigma>0`, all required
derivatives exist, and the spatially observed conditional velocity law
has support in `|V|<=B`. These are hypotheses of the lemma, not a
consequence of stable ellipticity. Put `W=V-u`, so `|W|<=2B`, and

    Y=Sigma^(-1/2) W,
    T_k=E[Y tensor Y W_k | observed position].

Since `E[Y tensor Y]=I`, for every vector `e`,

    |e^T T_k e| <= 2B |e|^2.

Consequently `||T_k||op<=2B`, `||T_k||F<=2B sqrt(d)`, and
`|tr T_k|<=2Bd`. These estimates use no inverse-pressure-weighted fourth
moment. They remain true after any spatial observation that preserves
the stated velocity support.

In MPE's notation write

    ell_k=partial_k log p,
    B_k=Sigma^(-1/2)(partial_k Sigma)Sigma^(-1/2),
    b_k=Sigma^(-1/2)partial_k u,

and

    Q_k=a q[ell_k-a tr(B_k)/(2q)]^2
          +a^2[tr(B_k)]^2/(4q)
          +(a/2)||B_k||F^2+a|b_k|^2.

The integrated third-moment term from MPE3 is the negative of

    kappa integral H sum_k
       [(a ell_k-(a/2)tr B_k)tr T_k-B_k:T_k].       (BPF1)

To verify this identity, differentiate
`(H/p) Sigma^(-1)`. The logarithmic derivative of `H/p` is
`a ell_k-(a/2)tr B_k`, while
`partial_k Sigma^(-1)=-Sigma^(-1/2)B_k Sigma^(-1/2)`.
Contracting with `C_ijk=p E[W_i W_j W_k]` gives exactly (BPF1).

The displayed positive form of `Q_k` gives

    |a ell_k-(a/2)tr B_k| <= C_d sqrt(a) sqrt(Q_k),
    ||B_k||F <= sqrt(2/a) sqrt(Q_k).

For the first inequality one can use the exact decomposition

    a ell_k-(a/2)tr B_k
      =a[ell_k-a tr B_k/(2q)]-(a/(2q))tr B_k

and then the first and third squares in `Q_k`. Since `0<a<=1`,
the absolute value of the integrand in (BPF1) is at most

    C_d B sqrt(a) H sqrt(sum_k Q_k).

For every Young parameter `eta>0`, it is therefore bounded by

    eta H sum_k Q_k + C_d a B^2 eta^(-1) H.        (BPF2)

The factor multiplying the zeroth-order term is `q-1`, not its inverse.
This supplies the bounded-support version of the fourth-moment payment
left open in MPE5. Spatial cutoffs add their ordinary third-moment
boundary flux and are not silently discarded.

## BPF2. The remaining heat-scale orientation is unfavorable at zero blur

On a torus, or after justified spatial boundary removal, put

    F(t,epsilon)=integral H,
    G(t,epsilon)=integral H tr(Sigma^(-1)).

For a conservative martingale velocity law with quadratic production
`A>=cI`, MPE3--MPE6 and (BPF2) imply

    partial_t F + eta partial_epsilon F + kappa c G
       <= C_d a B^2 eta^(-1) F.                    (BPF3)

This is a conditional inequality: a conservative martingale satisfying
all its hypotheses need not stay in a fixed bounded velocity set for a
prescribed long interval. It is useful for identifying the exact
algebraic and boundary issues, not for assuming such a law exists.

The auxiliary characteristic has
`epsilon(t)=epsilon(t0)+eta(t-t0)`. It points toward increasing spatial
blur. Thus a positive-time value at `epsilon=0` cannot be estimated from
a nonnegative earlier heat scale by following this characteristic.
Integrating (BPF3) over `0<epsilon<E` puts the unknown favorable-to-growth
term `+eta F(t,0)` on the right side. The positive production `G` might
still help in a more refined argument, but (BPF2) by itself does not
supply a bound on that incoming zero-blur face.

## BPF3. Exact moment reaction for a killed jump law

Take an actual kinetic jump law with even jumps truncated at a fixed
radius, and kill it when its velocity first exits a bounded open set
`U`. Denote its alive spatially observed moment measures by `p,j,P`.
Let `D(dt,dx,dz)` be the death measure at the EXIT velocity `z`, obtained
by integrating the original outgoing jump compensator against the alive
law. Write `D0` for its mass density and

    D2c=integral (z-u) tensor (z-u) D(dz)

at the same spatial observation. It is the exit velocity, not the
departure velocity, that enters these moments.

The original martingale moment source is `(0,0,p A)`; killing subtracts
the raw death moments `(D0,D1,D2)`. The resulting covariance equation
adds

    -D2c/p +(D0/p) Sigma

to MPE1. In the determinant-pressure equation the EXACT additional
reaction is therefore

    R_kill=(H/p)[kappa tr(Sigma^(-1)D2c)
                         -(q+kappa d) D0].         (BPF4)

This also follows by differentiating the moment functional against
removal of one unit of mass at `z`:

    D H[delta_z]=(H/p)[q+kappa d
                    -kappa (z-u)^T Sigma^(-1)(z-u)].

The positive part in (BPF4) is not a nonpositive mass-loss term. A bound
on velocity support does not bound it by a structural multiple of `H`.
Spatial Gaussian observation commutes with the raw killed moment
equations, so the same expression holds at each positive heat scale.

## BPF4. A constant-coefficient killed-law obstruction

This is an actual killed-process example, not a counterexample to the
original Holder target. Work in one velocity dimension with a fixed
`0<sigma<2`, a fixed constant `c0>0`, and the symmetric truncated stable
Levy measure

    K(dw)=c0 1_(0<|w|<1) |w|^(-1-sigma) dw.

Its finite quadratic production is

    A=integral w^2 K(dw)=2c0/(2-sigma)>0.

Let the killing interval be `U=(-B,B)` with fixed `B=2`. Take a spatially
homogeneous initial law on the unit torus, independent of the velocity,
and take the velocity prior

    (1-e) delta_0 + e delta_(B-delta),
    e=delta^(sigma/2),  0<delta<1/2.                 (BPF5)

The torus only removes irrelevant spatial boundary terms in this
countertest. Its conditional velocity moments are independent of
position, so all third spatial flux and all Gaussian spatial heat
dissipation vanish initially, at every observation scale. Put
`v1=B-delta`. Initially

    p=1,  u=e v1,  Sigma=e(1-e)v1^2.

Jumps from zero cannot leave `U`. Jumps from `v1` leave exactly when
`delta<w<1`. The outgoing rate is

    Q_delta=(c0/sigma)(delta^(-sigma)-1).

Consequently

    D0=e Q_delta,
    D2c=e integral_delta^1 (v1+w-u)^2 K(dw)
         >=e(1-e)^2 v1^2 Q_delta
         =(1-e) Sigma Q_delta.

Using the complete pressure equation, including the original positive
quadratic production and (BPF4), gives the one-sided derivative at zero

    (partial_t F)/F
       >=-kappa A/[e(1-e)v1^2]
           +[kappa-e(q+2kappa)] Q_delta.           (BPF6)

All these moment derivatives are finite for each fixed `delta>0`.
They follow directly by applying the killed generator to `1,v,v^2`;
the two initial atoms are strictly inside `U`. For each fixed `q>1`,
the bracket in (BPF6) is at least `kappa/2` when `delta` is sufficiently
small. The negative term is `O(kappa delta^(-sigma/2))`, whereas
`Q_delta` is of order `delta^(-sigma)`. Hence

    (partial_t F)/F >= c_(sigma,c0) kappa delta^(-sigma)

for all sufficiently small `delta` (the smallness threshold may depend
on `q`). The right side diverges. Throughout, the alive velocities stay
in the same fixed interval and the original small-jump ellipticity
constants are fixed.

Therefore there is no structural constant `C` for which the killed law
always satisfies the conservative inequality
`partial_t F+eta partial_epsilon F<=C F`: its heat derivative and spatial
third flux are zero in this example. Rare mass very near the killing
boundary is removed rapidly, decreasing conditional variance much
faster than total mass. The determinant inverse makes that loss an
arbitrarily large positive entropy reaction.

## BPF5. Exact scope for continuation

The bounded-support third-flux estimate (BPF2) is proved. It removes an
inverse fourth-moment requirement under that explicit support premise.
Two separate gates remain: obtaining an appropriate bounded or weighted
actual law without an uncontrolled reaction such as (BPF4), and paying
the zero-spatial-heat boundary in (BPF3). Hard velocity killing does not
resolve the first gate merely by preserving paths up to their exit;
(BPF5)--(BPF6) give an actual stable-small-jump obstruction to that
argument. A method that controls a special time-integrated killing
reaction, uses a different entropy, or exploits the exact retained
source remains possible and is not ruled out here.
