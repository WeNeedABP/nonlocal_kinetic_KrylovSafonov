# Common receivers give a positive far-mark part of the completed hinge current

Date: 23 November 2026 UTC. Author: `/root`.
Identifier: **FRC37**.
Status: proved localized receiving inequality; independent audit requested.
It does not pay the near-receiver part or the entire covariance copy.

## 1. Exact current and old pair

Use HCC37, exact `cdac4e0e23ff24d79836323b9d8d1a80bf60df68`,
and HPE37, exact `988fa0496328671ae425faede1f9ee56f8c767c1`,
with their independent audits. HPS37, exact
`bac7fefd83b3fa8a13a56a05e444b2670198c4dc`, gives the same physical
source completion before taking its scalar negative part. The one-sided
paired completion below was suggested by `/root/established_results`.

Fix the actual time, positive Gaussian covariance, old output y and an old
balanced pair `z_i=(x_i,v_i)` with positive amplitudes

    p_i=1-h_i(z_i)/L-s_i theta(y)>0,
    s_0=1, s_1=-1, m=p_0+p_1 in (0,2].                (F1)

The old pair Pi has exact one-slot marginals `K(y-z_i)p_i mu(dz_i)dy`.
All source and receiving heights below are the actual complementary caps
with their genuine common buffer; they are not prescribed independently
of the native field. The full physical row remains in [a,b].

## 2. One-sided completion keeps the nonnegative receiver term

Receive in slot i at `(x_i,u)` and set

    w_i=u-v_i,
    x_i'=1-h_i(x_i,u)/L-s_i theta(y),
    r_i=K(y-(x_i,u))/K(y-z_i)>0,
    t_i(u)=r_i (x_i')_+^2/p_i+p_i-2x_i'.              (F2)

Here K is expressed in the current physical chart; the same formula in
the terminal free chart uses its actual current mark translation. The
old decision theta(y) is held fixed in F2. Direct substitution gives

    K(y-z_i)p_i t_i
      =K(y-(x_i,u))(x_i')_+^2-K(y-z_i)p_i^2
                   +(2/L)K(y-z_i)p_i[h_i(x_i,u)-h_i(z_i)]. (F3)

This is the ONE-SIDED receiving increment after extracting the true
height source. No shifted-decision or receiving-height term is omitted.
Inactive sender slots contribute nonnegative receiving squares and may
be dropped only with that sign.

Because h_i>=0 and theta lies in [-1,1], x_i'<=2. Hence

    t_i>=p_i-2x_i'>=-4.                              (F4)

At the common receiving velocity u, the two theta terms cancel exactly:

    t_0+t_1
      >=m-4+(2/L)[h_0(x_0,u)+h_1(x_1,u)].             (F5)

The nonnegative Gaussian receiving squares were dropped only for the
lower bound F5. No comparison between their Gaussian ratios is needed.

## 3. Unequal actual rows and unequal stable mark densities

Let n=d+sigma. Suppose a measurable receiver region U has, for some
nonnegative function k(u) and finite C_n>=1,

    k(u)<=|u-v_i|^(-n)<=C_n k(u), i=0,1, u in U.       (F6)

Write `A_i(u)=q(z_i,u-v_i)|u-v_i|^(-n)`. Then
`a k<=A_i<=b C_n k`. Equations F4--F5 yield the pointwise bound

    A_0 t_0+A_1 t_1
      >=a k(t_0+t_1)-(b C_n-a)k[(t_0)_-+(t_1)_-]
      >=k{(2a/L)[h_0(x_0,u)+h_1(x_1,u)]-8b C_n}.     (F7)

The harmless positive term a(m+4)k was dropped in the last line. In
particular, if the native common-velocity receiving barrier has value
at least B0 throughout U and

    B0>=8(b/a)C_n L,                                 (F8)

then

    A_0 t_0+A_1 t_1>=(a B0/L) k(u)>=0.               (F9)

The constant in F8 is deliberately nonoptimal. Its role is to pay the
unequal positive jump rates as well as the two possible negative slots.
It does not assume receiver symmetry or equality of the two source rows.

## 4. A concrete far-receiver region and its true rate

Let `D_v=|v_0-v_1|>0` and take

    U_far={u: |u-v_0|>=2D_v},
    k(u)=min_i |u-v_i|^(-n).

The triangle inequality gives F6 with `C_n=3^n`. Moreover

    c_(d,sigma) D_v^(-sigma)
          <=int_(U_far) k(u)du
          <=C_(d,sigma) D_v^(-sigma).                 (F10)

Indeed |u-v_1| lies between half and three halves of |u-v_0| on this
region, and the full radial stable tail outside 2D_v has that rate.
For `D_v=0`, use any declared lower radius r>0 instead; then C_n=1
and the rate is exactly a structural multiple of r^(-sigma).

NCF35 gives the actual common-velocity barrier

    h_0(x_0,u)+h_1(x_1,u)
      >=B_H(|x_0-x_1|^(1/(1+sigma))),
    B_H(d)=min{H,[b_* log_+(1/d)-C_*]_+}.             (F11)

The convention at d=0 is B_H(0)=H. The common buffer only improves
this lower bound. Thus F8 on spatially compressed old pairs and F9--F10
give a positive completed far-receiver rate of order

    (a B0/L) D_v^(-sigma) dPi.                        (F12)

This is D_v^(-sigma), NOT the inverse observer variance kappa^sigma.
When the old pair has a large relative velocity compared with its
Gaussian scale, those two rates can differ substantially.

## 5. Legitimate use inside a complete-current argument

Equations F3 and the exact Pi marginals permit summing the two slot
integrals on their declared receiver regions, then integrating against
the same old pair. First perform the calculation with finite physical
cutoffs and on pair sets where the displayed rates are finite. Tonelli
applies to the retained nonnegative pieces. The signed remainder on the
complement must be retained with its actual mark domain; it is not zero.

If the estimate is applied only to an excess row supported on a finite
annulus, both receiver offsets must lie in that annulus and a positive
lower excess rate must actually be available. F7 does not invent such a
lower bound for a generic r>=0. Its unconditional stated version uses
the full row q in [a,b]. The full source extracted in F3 is used once.
An allocation to a reserved constant floor must likewise be declared
before using the resulting positive contribution elsewhere.

The new fact is that a large native common-velocity height barrier makes
a comparable-kernel far part of the COMPLETE source-extracted receiving
current positive, even for unequal actual rows and without comparing
Gaussian receiving kernels. It is stronger than bounding each negative
slot independently. The near-receiver residual, large relative-velocity
packets, and the literal removed covariance copy remain separate duties.
In particular this lemma does not evade LCO37's static copy obstruction
or prove a closed current estimate on the actual native history.
