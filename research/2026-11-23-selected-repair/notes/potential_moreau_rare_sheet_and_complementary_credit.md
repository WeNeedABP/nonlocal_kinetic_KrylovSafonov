# A rare-sheet diagnostic and the complementary Moreau receiving credit

Date: 23 November 2026 UTC. Author: `/root/repository_history`.
Identifier: **MRS37**.
Status: proved STATIC one-slot diagnostic, and a separate positive
receiving-annulus calculation when the complementary native slot is
restored. This is not a counterexample to the actual native QSL history
or to the original regularity target. It tests a concrete proposed
uniform strengthening of the quadratic-envelope current.

## 1. The exact target being tested

QSE37, `potential_quadratic_source_envelope_relative_gap_and_current.md`,
`ffc8eb9089f566b50757e9585d72eb0c371b3139`, has independent audit
`acedf701458ca6b2e507e97d2d191b135dff147d`. Its quadratic envelope is

    Q_k(v)=c inf_s [N_p(s)+k int(v-s)^2dmu],
    c=(k+1)/k, m=2/p,
    pi_s=2s^(m-1)B=2k(v-s).

QPW37, `potential_quadratic_envelope_normalization_and_parameter_window.md`,
`c337495c490be8db08d030dac395896bb9bb237f`, conditionally proposed a
reserve `(p k)^beta kappa^(sigma-2)V_Q`, with only a Cp clock and
an O(k) native-energy allowance. That premise was explicitly unproved
and could be restricted to the actual native two-slot history.

The first calculation below rules out its unrestricted ONE-SLOT
algebraic version. The second explains why the same construction does
not refute the two-slot native version: a large favorable receiving
term appears on the common complementary slot. Both calculations
retain the whole physical stable kernel.

## 2. Static prior, physical direction, and a true far collar

Use phase dimension at least two. After whitening choose the observer
`Gamma=p I` and a unit physical increment direction L. Choose a fixed
phase displacement a with both `a_L=a.L!=0` and a nonzero component
orthogonal to L. Thus the two atoms lie on distinct physical spatial
sheets. Fix `0<gamma<1`, and put

    k=p^(-gamma), epsilon=1/k,
    mu=epsilon delta_0+(1-epsilon)delta_a.             (S1)

For the ONE slot take v=1 at the rare atom and v=0 at the common atom.
Along the rare physical line choose a smooth true feature v(hL) that
is one for |h|<=R and zero for |h|>=2R, with R>=2. Along the common
physical line v(a+hL)=0 for every h. Such a smooth compact phase
feature is obtained using a transverse cutoff separating the sheets,
and a physical cutoff of radius R. A fixed power of this cutoff may
be used if desired. It is not claimed to be an exact native cap pair.

The full native physical energy satisfies, for any bounded row q,

    k int mu(dz)int q(z,h)[v(z+hL)-v(z)]^2 nu_sigma(dh)
                                      <=C R^(-sigma). (S2)

Only the rare sheet contributes, and its mass epsilon cancels k.
No physical mark outside the collar is deleted. The collar may be
made arbitrarily far, but its true receiving values remain zero.

## 3. Exact optimized source and Fisher scale

Write K_0=K_(pI)(y), K_a=K_(pI)(y-a), P=epsilon K_0+(1-epsilon)K_a,
and

    A_p=int P^(1-p)(epsilon K_0)^p,
    D=exp(-|a|^2/2)>0.

Gaussian affinity and subadditivity imply

    epsilon^p(1-epsilon)^(1-p) exp[-(1-p)|a|^2/2]
        <=A_p
        <=epsilon+epsilon^p(1-epsilon)^(1-p)
                                      exp[-(1-p)|a|^2/2]. (S3)

Since p log k tends to zero, A_p tends to D. The optimized source
at the only active atom is exactly

    s_0=k epsilon/(A_p+k epsilon)=1/(1+A_p),
    chi_0=B(0)s_0^(m-2)=A_p/epsilon=k A_p.             (S4)

Thus chi_0 is of order k and the optimized amplitude stays positive;
the source is not suppressed to zero merely by the Moreau penalty.
At the common atom its source feature is zero.

Let R_obs=s_0^m epsilon K_0/P and
`theta(y)=(1-epsilon)K_a/P`. Its exact physical logarithmic derivative
is `L.grad log R_obs=-a_L theta/p`. Therefore

    p V_L=(1-p)a_L^2 int P R_obs^p theta^2
                                 ->a_L^2 D/(1+D)^2.  (S5)

For the limit, restrict first to y=a+sqrt(p)xi with xi in a fixed
Gaussian ball. There theta tends uniformly to one and the weighted
integral tends to s_0^2 D times that Gaussian mass. The full integral
is bounded above by `N_p(s_0)=s_0^2 A_p`; then enlarge the fixed ball.
This proves S5 without interchanging an uncontrolled tail limit.
The QSE copy Fisher is V_Q=c V_L and has the same nonzero limit
after multiplication by p. Here kappa^2=1/p.

## 4. A whole-kernel upper bound for the actual raw current

Keep the exact canonical source at EVERY receiving phase, determined
by

    s_h+(B(hL)/k)s_h^(m-1)=v(hL).

The old negative-power test has the explicit form

    R_obs(y)^(p-1)
      =s_0^(2-m)[1+((1-epsilon)/epsilon)
                     exp(a.y/p-|a|^2/(2p))]^(1-p).    (S6)

Its logarithmic physical derivative is bounded by C/p, and its
second logarithmic derivative by C/p^2, independently of epsilon.
The same bounds hold for the Gaussian backprojection B: differentiate
S6 inside its positive Gaussian integral, and retain the corresponding
variance term in the second logarithmic derivative.

On |h|<=1 the native v is exactly one. Let ell=log B and u=log s_h.
Differentiating the canonical equation gives

    u'=-[(1-s_h)/(s_h+(m-1)(1-s_h))]ell'.              (S7)

The bracket is at most 1/(m-1), so |u'|<=C. Its derivative with
respect to s_h is exactly minus the reciprocal square of the
denominator. A second differentiation of S7 consequently gives
`|u''|<=C/p`, and hence `|s_h'|<=C`, `|s_h''|<=C/p`.
These constants are independent of k and p on the stated band.

The matched raw Euler test is

    Psi=c[(1-p)J+p k s_h(v_h-s_h)+k(v_h-s_h)^2].       (S8)

Also `R_obs^p` is bounded by one, its physical first derivative by
C, and its second derivative by C/p; the same holds for J=K(R_obs^p).
At the rare source, the first and second derivatives of Psi on this
unit neighborhood are bounded by Ck and Ck/p. At the common sheet
v=s=0, so only the bounded smooth base term c(1-p)J remains. The
rare prior mass epsilon=1/k cancels its factor k. Global boundedness
of the matched test handles all |h|>=1. Thus

    int mu |delta_h^2 Psi|
                       <=C min(|h|^2/p,|h|,1).        (S9)

For |h|<=1 this follows from the two derivative bounds, and for
larger marks from the global test bound. This controls the FULL
paired raw coefficient, before any bounded row is selected.

The native-v completion differs from that raw current only on
|h|>R. Its extra sending-price term is bounded by C R^(-sigma)
after weighting the rare source. Therefore, for every bounded
original even row, including any static raw maximizer,

    |P_Q|+k E_native <=C I_sigma(p)+C R^(-sigma),
    I_sigma(p)=
        1,                    0<sigma<1,
        log(e/p),             sigma=1,
        p^(1-sigma),          1<sigma<2.               (S10)

These orders follow by integrating S9 over (0,p), (p,1), and
(1,infinity) with density r^(-1-sigma). The small source-side layer
of the negative-power test is retained; it is why the all-order
bound is not simply O(1). In particular it would be incorrect to
look only at the separated transition of R_obs^p and ignore B.

## 5. What the one-slot calculation excludes

By S5, the proposed stronger reserve in this family is of order

    (p k)^beta kappa^(sigma-2)V_Q ~ k^beta,
    beta=sigma/2,

whereas its Cp error is `p kappa^sigma=p^(1-beta)`, tending to zero.
Choose

    max(0,2-2/sigma)<gamma<1

when sigma>1, and any 0<gamma<1 when sigma<=1. Then k^beta dominates
the whole-kernel bound S10. Taking a sufficiently far true collar
also makes the energy allowance harmless. Hence no uniform version
of QPW's proposed comparison can hold on ALL one-slot static data
with a large uncolored base and only that native-energy allowance.

This does NOT establish a native selected-history counterexample.
The common base here has no active complementary feature, so its
gray mass is macroscopic. The exact original native caps, actual
cohort entrances, temporal source law and global NCF geometry are
not asserted. The result excludes a sourcewise or one-slot algebraic
shortcut, not the two-slot target.

## 6. Restoring the common color produces a large positive credit

Now add a genuine second feature with v_1=1 on the common sheet and
zero on the rare sheet, retaining a far physical collar. Keep the
same prior and base P. Its old scalar power coefficient A_1 tends
to one, and its optimized source

    s_1=k(1-epsilon)/(A_1+k(1-epsilon)) ->1.

At a common-sheet receiver a+hL, its negative-power backprojection
has the lower bound

    B_1(a+hL)>=s_1^(2-m)(epsilon/(1-epsilon))^(1-p)
           exp[-(1-p)a_L h/p-(1-p)|a|^2/2].           (S11)

This is just the contribution obtained from `(1+x)^(1-p)>=x^(1-p)`
and the exact Gaussian exponential moment. Take a fixed receiving
annulus with `a_L h<=-b_0<0`, inside the true collar. The canonical
equation and S11 imply, uniformly on a smaller such annulus,

    limsup_(p->0) s_1(a+hL)<=exp(a_L h/2)<1.           (S12)

Indeed `B_1 s_receiver^(m-1)<=k`, and division of its logarithm by
m-1 leaves the term a_L h/2; all p log k and p log epsilon terms
vanish. Since native v_1 remains one at these receivers, the
Moreau penalty in S8 is at least c_0 k there. At the old common
source the test is bounded independently of k: `1-s_1=O(1/k)`,
J<=1, and pC=O(p).

On the opposite paired mark the test is nonnegative. Thus this
fixed annulus contributes at least a positive constant times k,
up to an O(1) old-value subtraction, under the common mass. The
other slot cannot remove this annular contribution by a negative
old test of comparable size. Every original row with a positive
lower bound retains this incoming credit.

This is an explicit positive RECEIVING-ANNULUS resource, not a
claim that the entire two-slot current is at least ck: other
mark regions and the copy still require their own allocation.
It does show why the one-slot diagnostic cannot simply be promoted
to the native two-slot setting. The common complementary slot
reacts strongly to precisely the shift used by the rare source.
