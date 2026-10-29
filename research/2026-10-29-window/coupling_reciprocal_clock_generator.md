# Reciprocal velocity and the position clock: exact generator and lower-order error

Date: 2026-10-29. Author: `/root/coupling`.
Status: elementary generator/time-change lemmas proved below; review pending.
These are interfaces for a possible actual hitting-time construction.
No singular hitting law or target counterexample is asserted here.

## RCG1. Stopped positive-velocity clock

Work in dimension one. Let an existing actual kinetic law have

    dX_t=V_tdt,
    L_k f(v)=PV integral [f(v+w)-f(v)]k_t(w)|w|^(-1-sigma)dw,
    lambda<=k_t(w)=k_t(-w)<=Lambda,       0<sigma<2,

zero symmetric-truncation velocity drift, and no continuous velocity
martingale part. The row may be predictable; the state-dependent
reconstruction below applies when it is Borel in (t,x,v,w).

Stop at the first exit from a fixed compact positive velocity cone
[v_-,v_+] with 0<v_-<v_+<infinity, retaining the actual exit jump.
Before that exit, position is a strictly increasing clock. Write s
for the position clock (subtract the initial X coordinate if desired),
T_s for its inverse physical time, and

    R_s=1/V_(T_s),       dT_s=R_s ds.

The pre-exit reciprocal state lies in a compact interval
K=[r_-,r_+]=[1/v_+,1/v_-]. Thus (T,R) is again kinetic, with T'=R.
The new time variable is s; the new position coordinate is the old
physical time T. Exit/boundary terms are retained when stopped tests
are used.

For r=1/v, an original velocity mark w becomes

    z=z_r(w)=1/(v+w)-1/v=-r^2 w/(1+rw),
    w=w_r(z)=-z/[r(r+z)].                                  (RCG1.1)

The exceptional single marks w=-v and z=-r have zero Levy measure.
Use compact smooth reciprocal-velocity tests supported inside a
positive cone, or their bounded smooth extensions, so that the
composition with 1/v is a legitimate stopped test. All identities
can first be localized strictly inside the cone.

## RCG2. Exact transformed jump kernel and the PV convention

The time-change factor is r. Changing mark variables gives

    |dw/dz|=1/(r+z)^2,
    k_t(w)|w|^(-1-sigma)dw multiplied by r
      =r^(2+sigma)|r+z|^(sigma-1)k_t(w_r(z))
                                      |z|^(-1-sigma)dz.             (RCG2.1)

Consequently the reciprocal generator is the symmetric-z principal
value operator with the displayed row. This statement retains its
principal-value drift; it is not a claim that the transformed row is
even or has zero symmetric-truncation drift.

Here is the truncation check. Original symmetric |w|>epsilon cuts
out the reciprocal interval between

    -r^2 epsilon/(1+r epsilon)
       and r^2 epsilon/(1-r epsilon).

Its endpoints differ from those of the symmetric interval
(-r^2 epsilon,r^2 epsilon) by O_K(epsilon^2). Near zero the transformed
row is uniformly bounded and a smooth test increment is O_K(epsilon).
The difference of the two truncated integrals is therefore
O_K(epsilon^(2-sigma)), which tends to zero. The original centered
pair is integrable by its C^2 Taylor bound, so the new symmetric PV
exists and has exactly the value in (RCG2.1). No extra drift is
silently dropped in replacing the cutoffs.

For sigma=1 the factor simplifies globally to r^3. If the original
row is written k(t,x,v,w), the new Cauchy row is

    a(s,T,r,z)=r^3 k(T,s,1/r,w_r(z)).                             (RCG2.2)

On the live compact cone it is uniformly Cauchy-comparable at every
receiving mark, not only at small marks. For other sigma, the exact
factor |r+z|^(sigma-1) need not be globally comparable to a constant;
RCG4 supplies a different even-principal-part comparison instead.

## RCG3. The exact Cauchy balance involution and inverse kernel

Reflect the ORIGINAL mark w to -w. Its reciprocal mark is

    phi_r(z)=z_r(-w_r(z))=-r z/(r+2z),
    phi_r(phi_r(z))=z.                                         (RCG3.1)

Away from the two exceptional points, original increment evenness
is therefore equivalent, at sigma=1, to

    a(s,T,r,phi_r(z))=a(s,T,r,z).                              (RCG3.2)

This is a Mobius balance, not ordinary z-evenness.

Conversely let a(s,T,r,z) be a Borel uniformly positive bounded
Cauchy row on r in K satisfying (RCG3.2). Define, for the original
live positive velocities,

    k(t,x,v,w)=v^3 a(x,t,1/v,1/(v+w)-1/v).                     (RCG3.3)

Then k(t,x,v,w)=k(t,x,v,-w), and if a_-<=a<=a_+ its physical bounds
are

    v_-^3 a_- <= k <= v_+^3 a_+.

At exceptional marks w=+-v, assign a common bounded value to the
pair; this enforces literal evenness and changes no operator. Formula
(RCG3.3) is a Borel state-row reconstruction on the stopped region.

In particular, from an ordinary even target row a_0(s,T,r,z), put

    a_M(s,T,r,z)=[a_0(s,T,r,z)+a_0(s,T,r,phi_r(z))]/2.          (RCG3.4)

It obeys (RCG3.2) and preserves the same pointwise ellipticity
interval. Define the exceptional value at the pole arbitrarily;
the reconstruction can then use the paired exceptional convention.

For a law with generator PV(a_M), the symmetric-truncation drift in
R coordinates is

    b_M=PV integral_(|z|<=1) z a_M(z)|z|^(-2)dz.

If a_0 is even and integral_(|z|<=1)|z||a_M-a_0||z|^(-2)dz is
finite, this equals the absolutely convergent difference integral

    b_M=integral_(|z|<=1) z[a_M(z)-a_0(z)]|z|^(-2)dz.           (RCG3.5)

Thus a jump change of measure from a_0 to a_M changes the drift by
exactly the amount required for the PV(a_M) generator. One must
retain that usual change-of-compensator drift; setting it to zero
after the change would produce the wrong reciprocal law. A proof
of equivalence for a specific infinite shell family is a separate
obligation, not supplied merely by these algebraic identities.

## RCG4. An even principal part and a genuine sigma/2 error

There is also a useful comparison valid for EVERY 0<sigma<2 and
every bounded Borel original even row, without a mark derivative.
For a bounded Lipschitz reciprocal test g, freeze its T coordinate
and replace the nonlinear reciprocal mark by its linearization
-r^2 w. Define

    L_lin g(r)
      =(r/2) integral [g(r-r^2w)+g(r+r^2w)-2g(r)]
                                             k_t(w)|w|^(-1-sigma)dw.

Its ordinary increment-even row in z coordinates is

    a_lin(s,T,r,z)=r^(1+2sigma)k_t(-z/r^2),                    (RCG4.1)

and it has uniform stable bounds on r in K. Let A=||g||_infinity
and B=Lip(g). The exact reciprocal generator satisfies

    |L_rec g(r)-L_lin g(r)|
          <=C_K [A+A^(1-sigma/2) B^(sigma/2)].                  (RCG4.2)

The zero-A case is interpreted as zero. The formula is first an
identity for bounded smooth g and then a bound on the difference;
one need not claim that each individual principal-value operator is
defined for every merely Lipschitz test at sigma>=1.

To prove it choose delta_K>0 with |rw|<=1/4 for |w|<=delta_K.
The exact identity gives

    |z_r(w)+r^2w|<=C_K |w|^2.

The corresponding receiving-value difference is at most
min(2A,C_K B|w|^2). The same estimate holds at -w. Integrating these
differences, with the bounded original row and clock factor, gives

    C_K integral_0^(delta_K)
                min(2A,C_K B u^2)u^(-1-sigma)du
       <=C_K A^(1-sigma/2)B^(sigma/2).

This follows by splitting at the equality scale, or by extending
the nonnegative integral to infinity and scaling. The remaining
original marks have finite mass and cost C_K A. This proves
(RCG4.2), including the full receiving tail and the reciprocal pole.

The estimate compares test values before changing mark variables.
It is therefore valid even when k oscillates arbitrarily rapidly
in w. A pointwise estimate of a(z)-a(-z), which would require
unavailable mark regularity, is not used.

Conversely, any desired even principal row ell(s,T,r,z) with fixed
bounds is realized in (RCG4.1) on the live cone by choosing

    k(t,x,v,w)=r^(-1-2sigma)ell(x,t,r,-r^2w),       r=1/v.     (RCG4.3)

The exact transformed operator then equals that principal operator
plus the explicitly bounded error (RCG4.2). All original physical
bounds remain finite and strictly positive on the cone.

## RCG5. What this pays for a focal test, and what it does not

For a family g_j(T,r)=G_j(n_j T,M_j r) with uniformly bounded
G_j and uniformly bounded derivatives in the second coordinate,

    ||g_j||_infinity<=C,       Lip_r(g_j)<=C M_j.

The generator error in (RCG4.2) is consequently
O(1+M_j^(sigma/2)), independently of the potentially much larger
position frequency n_j. On a clock interval of length at most
L M_j^(-sigma), its integrated error is O_L(M_j^(-sigma/2)).
This is a summably small test error for geometrically increasing
M_j. It is an explicit local input for a focal-carrier construction,
not by itself a preservation theorem for its terminal law or all
of its correlations.

Likewise, (RCG3.4) gives an exact Cauchy row with the balance needed
for inverse reconstruction. To transfer a terminal singular carrier
by change of measure, one must prove strict path-law equivalence,
pay the infinite-shell quadratic likelihood cost, and match (RCG3.5).
Neither a small coefficient error nor a finite entropy bound alone
is silently substituted for those steps.

Finally, a surviving reciprocal path reaches a fixed position-clock
level s_* at the original physical time T_(s_*). Up to the cone exit,
that is its first original hit of X=s_*. A positive survival event
and a null carrier for T_(s_*) would therefore yield a singular
component of an original hitting-time law. They must still be proved.
This note constructs the stopped generator interface only. A global
original state-kernel extension and its law, or an explicitly retained
predictable continuation after exit, require their own construction;
they are not inferred solely from the stopped algebra. Pasting an
independent additive stable continuation after the exit can retain
the original predictable stable bounds, but if the path later reenters
the cone that rule need not be a single Borel state kernel. A claim
about one such kernel requires an additional continuation argument.
