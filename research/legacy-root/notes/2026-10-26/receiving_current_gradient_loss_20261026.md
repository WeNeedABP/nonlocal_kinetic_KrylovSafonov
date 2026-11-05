# The receiving-current gradient loss is necessary on actual PDE laws

Date: 2026-10-26. Author: `/root/clock_variance`.
Status: complete auxiliary calculation, author checked; separate review requested.
This does not refute COR2 or the target Holder estimate.

## RGL1. An admissible low-order family

Fix sigma in (0,1) and use the constant kernel

    K(v,v+w)=|w|^(-1-sigma).

Choose a smooth cutoff chi supported strictly inside (1/8,5/8), equal to
one on [1/4,1/2]. Choose a smooth probability density H supported in a
compact subinterval J of (1/4,1/2), with H>=h_0>0 on a nonempty interval I.
Fix an exponent b with sigma<b<1, put a_n=n^(-b), and set

    f_n(t,x,v)=(a_n/2)chi(v)[1+sin(nv)],
    h_n(t,x,v)=-L_K f_n(v).                           (RGL1.1)

These are bounded classical solutions of the exact target equation in
d=1, with the fixed ellipticity tuple lambda=Lambda=1. They satisfy

    ||f_n||_infinity<=a_n,
    ||h_n||_infinity<=C a_n n^sigma ->0,
    sup_v Gamma_K(f_n)(v)<=C a_n^2 n^sigma ->0.        (RGL1.2)

For the generator bound, use the even second difference, bounded by
C a_n min(n^2 w^2,1), and split at |w|=1/n. For Gamma, use
|f_n(v+w)-f_n(v)|^2<=C a_n^2 min(n^2 w^2,1), and split at the
same scale. Smooth cutoff derivatives are absorbed in C for n>=1.
These bounds hold on all velocities, so the source is uniformly bounded
on Q. The family tends uniformly to zero; its small amplitude is essential
to its interpretation as a current-regularity test.

Let V be the actual symmetric stable velocity process starting at zero,
with this constant kernel. Use backward physical time S=s_0-r and
X_r=-integral_0^r V_t dt. Stop at

    tau=T wedge inf{r: |V_r|>=R},

where R=3/4 and 0<T<1/8, s_0=3/4. Before the stop, all equation-source
states are strictly inside Q. Include a terminal exit jump in stopped
Dynkin identities, as in SWG. The occupation integrals below use r<tau.
The stable paths are cadlag and V_0=0, hence tau>0 almost surely and

    0<E tau<=T.

The same original process and stopping rule are used for every n.
There is no added jump mechanism, suppressed residual noise, or
solution-dependent observation law. The original actual energy satisfies

    E_n:=E integral_0^tau Gamma_K(f_n)(V_r)dr
          <=C T a_n^2 n^sigma ->0.                  (RGL1.3)

## RGL2. The exact receiving-current defect

Choose the fixed small-jump calculation cutoff L>2(R+sup|J|). It splits
the calculation only; the actual process retains all original jumps.
For the constant kernel SGC's positive flux is

    B(z)=2 1_(|z|<L) integral_(|z|)^L
                                 (w-|z|)w^(-1-sigma)dw.

Because sigma<1, B is bounded and belongs to W^(1,1)(R). For 0<|z|<L,

    B'(z)=-(2/sigma)sign(z)(|z|^(-sigma)-L^(-sigma)),

and it is zero outside [-L,L]. Thus its derivative is integrable.
There is b_0>0, depending only on the fixed parameters, such that

    B(u-v)>=b_0   for |v|<=R, u in J.                (RGL2.1)

Use the full SWG three-current in coordinates (s,y,u), y=x-us, with no
survival loss (xi=1). Let D_n=J_(f_n)^in-J_(f_n)^out. Its u-component is

    (D_n)_u
      =-E integral_0^tau integral H(u)B(u-V_r)
          [f_n(u)-f_n(V_r)] delta_(S_r,X_r-uS_r,u) du dr.

Define its projected coefficient

    q(u)=H(u)E integral_0^tau B(u-V_r)dr,
    A_n(u)=H(u)E integral_0^tau B(u-V_r)f_n(V_r)dr,
    w_n(u)=q(u)f_n(u)-A_n(u).

Then the pushforward of (D_n)_u onto the u axis is -w_n(u)du.
The derivative bounds on B, Tonelli, and the bounded H,H' imply

    ||q'||_L1<=C E tau,
    ||A_n'||_L1<=C a_n E tau,                        (RGL2.2)

while positivity gives

    q(u)>=b_0 E tau H(u).                            (RGL2.3)

These assertions do not require a density of the source velocity law.
The coefficients q and the observation law do not depend on n.

For every smooth compactly supported phi(u), testing the full divergence
with phi(u) times a smooth (s,y) cutoff equal to one on the compact
current support gives exactly

    <div D_n,phi>=integral w_n(u)phi'(u)du
                =<-w_n',phi>.                       (RGL2.4)

Thus the projected divergence is the finite signed measure -w_n'(u)du.

## RGL3. Vanishing defects in total variation can have diverging divergences

On the support of q, chi=1, so

    (q f_n)'=(a_n/2)q'(1+sin(nu))
                       +(a_n n/2)q cos(nu).

Using RGL2.2--3 and the interval I where H>=h_0, obtain

    ||(q f_n)'||_L1
       >=(a_n n/2) integral q|cos(nu)|du-Ca_n
       >=c a_n n-Ca_n

for all sufficiently large n. The last estimate follows from
integral_I |cos(nu)|du>=c_I>0 uniformly for large n. Hence

    ||w_n'||_L1
       >=||(q f_n)'||_L1-||A_n'||_L1
       >=c a_n n-Ca_n ->infinity.                   (RGL3.1)

Here c>0 is fixed because E tau>0. On the other hand, every component of
D_n has total variation at most C a_n, simply because
|f_n(u)-f_n(V_r)|<=a_n and the SGC current weights have bounded mass.
Consequently

    ||D_n||_TV ->0,
    ||projected div D_n||_TV ->infinity,             (RGL3.2)

while both the actual source-energy budget and the actual PDE source
norm tend to zero by RGL1.2--3.

If the full divergence were a finite measure with a proposed uniform
total-variation estimate, its norm would dominate the projected norm
in RGL2.4. Thus no bound tending to zero with E_n, ||h_n||_infinity,
and ||f_n||_infinity can control the full receiving-current defect
divergence in total variation, even on these admissible constant-kernel
PDE examples. In fact those vanishing inputs do not give any fixed
finite uniform bound for that divergence.

## Exact scope

SWG3.2 controls the receiving-current defect with a gradient norm on the
test. RGL shows that one cannot simply delete that gradient norm and
replace the weak defect by a small finite-measure divergence using only
the displayed actual energy and source budgets. The obstruction is
stronger than a velocity-slice example: the functions solve the stated
PDE with vanishing source, and the current is taken along an actual
original stable path.

The family has only a low label and f_n tends uniformly to zero. It
does not violate the two-label COR2 comparison, nor does it refute a
uniform Holder estimate with a sufficiently small exponent. It uses
sigma<1; no all-sigma impossibility is claimed. A productive clock
comparison must retain the weaker defect norm, exploit its special
signed form, or use information beyond these budgets.
