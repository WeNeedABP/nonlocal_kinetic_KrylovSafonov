# Fixed-Minty threshold corrections expose the hidden perimeter distribution

Date: 2026-10-28. Author: /root/entropy_compatibility.
Status: exact algebraic/distributional reduction. No source-sensitive
finite-boundary estimate is proved.

Use the full planar Airy hypothesis and MAR on a common original physical
coordinate patch z=(t,y):

    A=D2U=[[rho v^2,-rho v],[-rho v,rho]],
    G=(Id+partial U)^(-1), P=Id-G=grad Psi,
    DP=[[a,b],[b,d]].

Here v is the physical velocity, while b denotes the matrix entry DP12.
On the ordinary Minty region R, `DP=A/(1+trace A)` at z=G(s). On its
exceptional region E, `DG=0, DP=Id` almost everywhere. The bounded Hessian
DP is defined distributionally on the common Minty patch. All formulas
below are local and tested compactly inside that patch.

## EMT1. The two conserved moments already hide the full perimeter

The ordinary physical mass and momentum currents are

    B0=(rho,rho v),       B1=(rho v,rho v^2),
    div B0=div B1=0.

Their ordinary-area lifts, extended by zero on E, are

    L0=1_R (d,-b)=(d,-b)-1_E(1,0),
    L1=1_R (-b,a)=(-b,a)-1_E(0,1).                         (EMT1.1)

Mixed derivatives of the single potential Psi commute, so, as exact
distributional identities,

    div L0=-partial_1 1_E,
    div L1=-partial_2 1_E.                                (EMT1.2)

Indeed `partial_1 d=partial_2 b` and `partial_1 b=partial_2 a`.
Consequently BOTH of these lifted boundaries are locally finite Radon
measures if and only if E has locally finite perimeter. Their physical
boundaries nevertheless vanish. This does not assert that E fails to have
finite perimeter for a particular Airy example. It identifies the full
hidden obligation that a generic inverse-boundary argument would have to
pay even for the two conserved moments.

The current push remains exact: `G_#(DG L_j ds)=B_j dz`. If the lifted
boundary is finite, it pushes to zero; it need not itself vanish because
G can collapse fibers. Thus these formulas do not contradict the valid
forward normal-current boundary theorem.

## EMT2. Every physical hinge in one fixed resolvent

For a threshold c define the physical upper hinge current

    C_c=rho(v-c)_+ (1,v).

Its ordinary-area lift, zero on E, is

    L_c=1_R 1_{-b-cd>0}(-b-cd,a+cb).                       (EMT2.1)

To check this on R, write `d=rho/(1+trace A)` and `b=-dv`;
then `-b-cd=d(v-c)` and `a+cb=dv(v-c)`.

Set `H_c=P1+cP2` and let J rotate a gradient by
`J(h1,h2)=(-h2,h1)`. The corresponding full canonical field is

    K_c=1_{-partial_2 H_c>0} J grad H_c.

On E its value is `1_{c<0}(-c,1)`. Hence

    L_c=K_c-1_E 1_{c<0}(-c,1),
    div L_c=div K_c+1_{c<0}(c partial_1 1_E-partial_2 1_E). (EMT2.2)

At c=0 the correction vanishes, agreeing with the HHE canonical field in
its chosen frame. For other thresholds it cannot be silently omitted.
The Galilean-frame resolvent used separately for each c avoids this
particular displayed correction by changing coordinates, but then the
Minty map itself depends on c. It does not justify integrating fixed-map
canonical boundaries as if they were all the original hinge lifts.

## EMT3. Integrating thresholds retains an explicit vacuum correction

Let psi be smooth and compactly supported in the threshold variable, and
put

    eta(v)=integral psi(c)(v-c)_+ dc.

The physical entropy current is `rho eta(v)(1,v)`. Its ordinary lift
L_eta is the integral of L_c against psi(c) dc. The corresponding full
canonical integral K_eta satisfies

    L_eta=K_eta-1_E(eta(0),eta'(0)).                        (EMT3.1)

This follows directly from integrating `1_{c<0}(-c,1)`. It is an equality
of locally integrable vector fields and therefore of their distributional
divergences. Compact support in c makes the integrated fields bounded:
on R the linear growth of eta is controlled by
`rho(1+v^2)/(1+trace A)<=1`, and on E the correction is constant.
If desired, affine entropy terms can be added using EMT1; their correction
is precisely the corresponding affine pair `(eta(0),eta'(0))`.

For nonnegative psi, actual physical hinge positivity gives a nonnegative
physical entropy source. That statement alone does not identify the
independent perimeter distributions in EMT3.1. In particular, the source
budget cannot be transferred to the uncorrected canonical integral by
ordinary Fubini: the correction has not disappeared. A new estimate using
positivity, convex compatibility, and the exceptional-set geometry is
still required. This note neither refutes such a stronger estimate nor
claims it follows from the conserved moments.

These identities sharpen the remaining source-sensitive question: can
all actual positive hinge sources bound the relevant signed filling or
perimeter terms after their exact corrections are included? EWS and EGS
rule out generic weak-Sard and mere every-threshold nonresidence answers;
EMT isolates the extra distribution that threshold integration must handle.
