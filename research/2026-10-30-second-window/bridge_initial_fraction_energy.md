# The even bridge pays its initial fraction edge as well

Date: 2026-10-30. Author: `/root/bridge_intrinsic_energy`.
Status: proved initial-fraction estimate and full-fraction version of the
BPR remainder budget; independent audit requested. Current-mark weights
and their chronological endpoint terms remain separate obligations.

Inputs: [BIE](bridge_intrinsic_coefficient_energy.md),
[UFS](clock_universal_bridge_flux_score.md), and
[BPR](bridge_weighted_power_remainder.md).

## BIF1. The apparent initial score singularity cancels for even tilts

Use UFS notation `A=(1-u)H`, with the even bounded positive endpoint
tilt f. The combined-score remainder is

    R=b/u+A b-A B/u+Delta F
      =[b-H B]/u+H B+A b+Delta F.                         (BIF1)

Evenness gives `b(u,0)=0` and `D^3 log h(u,0)=0` at every u<1. The
first bracket is therefore cubic in B near zero, not merely linear.
The explicit factor u^-1 in BIF1 is harmless in square mean because
`B_u` is of order sqrt(u).

Here is a uniform estimate that also retains the tilt's entropy.
Normalize `r=f/h(0,0)` so `integral r g_1=1`; its bounds are structural.
With `Ent=integral r log r g_1`, strict convexity on the bounded range
of r gives

    integral |r-1|^2 g_1<=C Ent.                          (BIF2)

Indeed `r log r-r+1 >=(r-1)^2/(2 sup r)`. Put
`hbar(u,x)=P_(1-u)r(x)`. Derivatives of log hbar and log h agree.
For `0<=u<=1/4`, Gaussian kernel differentiation and weighted
Cauchy--Schwarz imply, for every derivative order `0<=j<=4`,

    |D^j(hbar-1)(u,x)|
      <=C_j sqrt(Ent)(1+|x|^j) exp(|x|^2/2).              (BIF3)

For j>=1 the derivative of the constant 1 vanishes. To verify the
kernel estimate explicitly, put tau=1-u. Completing the square gives

    integral g_tau(z-x)^2/g_1(z) dz
                   =C_tau exp(|x|^2/(2-tau)).

The constants C_tau stay bounded for `3/4<=tau<=1`; differentiating the
Gaussian adds a polynomial of degree j. Taking the square root and
using `2-tau>=1` gives BIF3. This derivation differentiates only the
Gaussian kernel, not the measurable r.

The positive lower bound on hbar and the usual finite formulas for
D^j log hbar, j<=4, now give the convenient common bound

    |D^j log h(u,x)|<=C sqrt(Ent) exp(3|x|^2),
                  j=1,2,3,4,  0<=u<=1/4.               (BIF4)

Products of the bounds in BIF3 have at most four factors. Since Ent is
structurally bounded, their powers of Ent are at most a structural
constant times sqrt(Ent); polynomial factors are absorbed by increasing
the fixed Gaussian exponent to 3. Constants may depend on dimension and
the fixed tilt ratio, but not on f.

Taylor's formula along the segment from zero to x, using the two parity
cancellations above, implies

    |b(u,x)-H(u,x)x|<=C sqrt(Ent)|x|^3 exp(3|x|^2),
    |b(u,x)|+|Delta F(u,x)|
                    <=C sqrt(Ent)|x| exp(3|x|^2).         (BIF5)

The same bound for Hx follows directly from BIF4. In the term A b,
use the structural uniform bound on A from GTC rather than multiply
unnecessary exponentials. Equations BIF1 and BIF5 give

    |R(u,x)|<=C sqrt(Ent)
                  (|x|^3/u+|x|) exp(3|x|^2).             (BIF6)

## BIF2. Full-fraction and weighted initial-fraction energies

The actual tilted Brownian density is at most a structural multiple of
g_u. For `0<u<=u_*:=1/24`, the factor exp(6|x|^2) in the square of
BIF6 is absorbed by half the Gaussian decay. Gaussian moments therefore
give

    E_Q |R_u|^2<=C Ent u,      0<u<=u_*.                 (BIF7)

For example the cubic term contributes
`u^-2 E_g[u]|B|^6 exp(6|B|^2)<=C u`, and the linear term also contributes
C u. On `[u_*,1)`, UFS4 with eta=u_* already gives the integrated
entropy bound. Consequently, for every fixed `0<=beta<2`,

    integral_0^1 u^(-beta) E_Q|R_u|^2du<=C_beta Ent.       (BIF8)

Only the small-u integral uses beta<2. There is no unproved terminal
endpoint derivative bound: the interval near u=1 is paid by BIE's exact
entropy identities through UFS4.

In particular UFS6, UFS8 and UFS11 extend from `[eta,1)` to the FULL
interval `(0,1)` with structural constants. Their versions with an
additional factor u^-beta also hold for beta<2. Arbitrary prehistory
mixtures and common Gaussian observations preserve these bounds by
the same conditional Jensen argument. Evenness is used in BIF1--7;
it is an exact assumption of the target and the GTC construction.

## BIF3. Full-fraction power remainder with the actual future covariance

Suppose the auxiliary covariance retains both the remainder of the
current clock interval and a future transverse interval:

    S(u)>=c_0 q(1-u) L_0 L_0^T+b_0 L_h L_h^T,
    L_0=(0,I_d)^T,   L_h=(-h I_d,I_d)^T,
    c_0>0,     1<=b_0<=2.                               (BIF9)

The constants are fixed; additional positive covariance may remain.
BPR1--2 add the ACTUAL traversed bridge variance `C_*q u` in the
velocity block. Since

    c_0 q(1-u)+C_*q u>=min(c_0,C_*)q,

the determinant argument from BPR gives

    ||m||_infinity<=C q^(-d/2)h^(-d),       0<u<1.        (BIF10)

Combine this with the full-fraction UFS11 supplied by BIF8. For
`p=1+delta in (1,2)`,

    q integral_0^1 integral m^(p-2)|E_S|^2 dz du
                    <=C q^(-d delta/2)h^(-d delta).       (BIF11)

The all-current-size and all-lag weighted integral BPR8 therefore holds
with the full bridge interval `(0,1)` instead of `[eta,1)`, under exactly
its conditions `d delta/2<1-sigma/2` and `d delta<1`.
There is no artificial positive-fraction starting edge in this remainder
estimate. Even when BIF9 is not assumed, BPR4 and the weighted version
of BIF8 yield the same full-fraction bound whenever `d delta/2<2`.
The stricter BPR conditions already imply that inequality.

## BIF4. What remains after this improvement

The incoming-velocity posterior in UFS13 is still a signed term, and
BIF11 is still only a quadratic error estimate requiring a matching
Fisher payment when used in a power identity. The current-mark weight
`min(q,1)` cannot be inserted into a chronological entropy telescope
without retaining the resulting weighted endpoint terms. Finiteness
of the total small-clock size does not bound those terms when the raw
spatial entropy can be unbounded.

Thus this note removes a spurious initial-fraction loss in the
non-Gaussian remainder calculation. It does not remove the true
actual-prior/current-weight obstruction or claim the target is solved.
