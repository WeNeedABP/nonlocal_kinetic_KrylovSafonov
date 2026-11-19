# Entropy dilation forces the kinetic endpoint logarithmic coefficient

Date: 19 November 2026 UTC. Author: `/root`.
Identifier: **EDO32**, version 1.
Status: proved general entropy lemma and scoped observer obstruction;
independent audit requested. No obstruction to the complete native
current, and no target counterexample, is asserted.

## 1. Sources and the exact endpoint variable

The complete ETO32 source was read at
`native_exponential_tempered_causal_observer_endpoint.md`, blob
`c9866016b67dfda3a48b3d67e39fb32f3cf51401`, with its independent
review `6638bdd6c7b40d26703aa4b88d61ba2a2dcb997c`.
The complete earlier DTC32 source
`alternative_diagonal_endpoint_tilt_and_osgood_floor.md` was also
read. DTC proves the same necessary kinetic coefficient for its
hard-cap observer by explicit diagonal cumulants and saddlepoints.
The argument below gives that coefficient for ETO directly from
relative entropy and a linear exponential moment. It does not
import hard-cap tail asymptotics into the exponential observer.

Fix `1<sigma<2`, an ETO observer with `m=0`, and its normalized
strictly positive smooth density p on R^(2d). Its actual linear
exponential moment is finite:

    M_p=int exp(eta |z|)p(z)dz<infinity
                         for some eta>0.                 (EDO1)

Put `a=1+1/sigma`, `b=1/sigma`, and define the linear vector field

    C(x,v)=(a x+v,b v),       tr C=d(1+2/sigma).

The exact unweighted causal age/transport identity and kinetic
scaling identify the normalized vertical endpoint variable as

    J(z)=B_1 p(z)/p(z)
        =-tr C-Cz.grad log p(z).                         (EDO2)

Here B_1 denotes the PUSHED-FORWARD normalized endpoint: its
velocity multiplier is `b_observer*c^(-sigma)*exp(-|w|)` against
`|w|^(-d-sigma)dw`. It is not the unscaled physical endpoint
`b_observer*exp(-|w|/c)` acting directly on p. The symbol
`b=1/sigma` in the displayed vector field is unrelated to the
observer intensity `b_observer`.

The sign follows from
`B_h K_h=partial_h K_h-z_v.grad_(z_x)K_h` at m=0.
In ETO's normalized scaling the common spatial/velocity factor c
cancels from the shear term. Equivalently EDO2 can be taken as the
definition for the general entropy lemma below, independently of
any Levy representation. Every integral of J against a compactly
supported smooth density is finite.

## 2. A general entropy-dilation proof

For every zeta greater than `1/a=sigma/(1+sigma)`,

    int p(z) exp(zeta J_+(z))dz=infinity.                (EDO3)

Suppose to the contrary that this integral M_J is finite. Choose
a smooth compactly supported probability density rho_0 with
finite entropy, supported where `|x+v|>=c_0>0`. Push it forward by
the genuine linear flow:

    rho_t=(exp(t C))_# rho_0,       t>=0,
    H(t)=int rho_t log(rho_t/p).

For each finite t its support is compact, p is positive there,
and H is finite and differentiable. Changing variables in the two
entropy terms gives the EXACT identity

    H'(t)=-tr C-int rho_t Cz.grad log p
          =int rho_t J.                                (EDO4)

The elementary Gibbs entropy inequality, obtained by applying
nonnegativity of relative entropy to the density proportional to
`p exp(zeta J)`, gives

    int rho_t J <=[H(t)+log M_J]/zeta.

Here replacing J by J_+ only enlarges the normalizing moment; no
claim that J is nonnegative is needed. Gronwall therefore gives

    H(t)<=C_0 exp(t/zeta)+C_1.                          (EDO5)

On the other hand the same Gibbs inequality with EDO1 gives

    H(t)>=eta int |z|rho_t(dz)-log M_p.                 (EDO6)

The exact flow has

    v_t=exp(bt)v_0,
    x_t=exp(at)x_0+[exp(at)-exp(bt)]v_0,
    x_t+v_t=exp(at)(x_0+v_0).

Thus `|z_t|>=|x_t+v_t|/sqrt(2)>=c_0 exp(at)/sqrt(2)` on the
entire transported support. EDO6 is bounded below by
`c exp(at)-C`, contradicting EDO5 when `1/zeta<a`. This proves
EDO3. The argument uses neither an asymptotic formula for p nor
derivatives of a saddlepoint or rate function.

## 3. Consequence for every generic bounded-weight logarithmic clock

Suppose a proposed observer-only estimate applies to EVERY
measurable `0<=ell<=1`, with `B=int ell p`, and has the form

    int ell J p <=gamma B log(C/B)+C' B,                (EDO7)

with fixed finite C,C' and gamma>=0. Then necessarily

    gamma >= (1+sigma)/sigma.                          (EDO8)

For gamma>0, apply EDO7 to `ell=1_{J>R}`. Whenever its mass is
positive, it gives `P_p(J>R)<=C'' exp(-R/gamma)`. Hence
`int p exp(zeta J_+)<infinity` for every `zeta<1/gamma`.
If gamma<a, one can choose `1/a<zeta<1/gamma`, contradicting
EDO3. If gamma=0, EDO7 makes J essentially bounded above, which
contradicts EDO3 directly.

The same conclusion holds when the left side uses J_+ instead of
J, or when an O(B) term is absorbed into C. It is a necessary bound
for a GENERIC weight estimate. A class of genuine optimized native
Brier weights may obey a stronger estimate; no inclusion of all
indicator weights in that class is asserted.

## 4. The exponential observer has no hidden faster radial tail

For ETO's fixed normalized law there are constants c,C,R_0>0 with

    exp(-C R)<=P_p(|Z|>R)<=C exp(-c R), R>=R_0.        (EDO9)

The upper bound is EDO1. For the lower bound use the ACTUAL ETO
Levy measure in its fixed late-age interval, for example
`r in [3/4,1]`, with velocity marks in a fixed cone and
`3R<|w|<4R`. Their finite intensity is bounded below by
`c R^(-sigma)exp(-C R)` and above by a fixed finite constant.
Require exactly one such mark and no other mark with `|w|>1`.
This compound-Poisson event has probability at least a constant
times that intensity. It is independent of the full compensated
small-mark part, which has finite second moment. For all large R,
the latter has norm at most R with probability at least one half.
The chosen phase jump has norm at least 3R, so their sum has norm
greater than R. The polynomial prefactor is absorbed into exp(-CR).
No nonphysical tail or omitted infinite small-mark activity is used.

## 5. Exact limitation of the scalar Osgood/noise-cutoff route

Even grant zero adverse physical source and a positive fixed coarse
risk. A scalar diagonal inequality

    dE/dt>=-(gamma/h)E log(C/E),       h=T-t,

propagates only a lower bound of the form

    E_f>=C exp[-A h_f^(-gamma)]                       (EDO10)

at small fine age h_f, with fixed positive A. If this inequality is
proved by a generic EDO7 endpoint bound, gamma must satisfy EDO8.

In the existing sharp-modulus fine-face proof a retained normalized
noise ball of radius R_f must satisfy at least

    R_f<=C h_f^(-1/sigma),                            (EDO11)

and the actual decision-gap constraint is stricter (DTC12--13).
ETO's discarded-noise term is the genuine probability in EDO9.
Its negative logarithm is therefore at most C R_f+C. For every
allowed radius and every gamma satisfying EDO8,

    [C R_f+C]/h_f^(-gamma)
          <=C h_f^(gamma-1/sigma)+C h_f^gamma ->0.    (EDO12)

Thus that discarded-noise certificate cannot produce an upper fine
bound smaller than the scalar Osgood lower scale. There is a strict
kinetic power gap, even at the smallest allowable gamma. Enlarging
the testing parameter cannot remove this noise term while keeping
the same retained-radius certificate. In particular the established
fixed-parameter power fine faces are insufficient for EDO10.

This does NOT bound the actual optimized risk below by a noise-tail
probability: the real loss may be much smaller on far outputs.
Nor does it reject the favorable original reserve, own-amplitude
dissipation, conditional actual capacity or a sharper same-output
estimate. Those are additional structures omitted by the scalar
endpoint-only certificate. The unrestricted target remains open.
