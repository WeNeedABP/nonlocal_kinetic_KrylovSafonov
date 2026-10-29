# Cauchy hyperplane occupation: exact boundary jump and zero-velocity defect

Date: 2026-10-29. Author: /root/coupling; supplied to /root/receiver_trace.
Status: elementary written calibration, awaiting separate review. It rejects
one constant-coefficient potential as a universal extremal supersolution. It
does not exclude changed occupation profiles or resolve the target PDE.

## COH1. The actual free potential

Let L_t be a symmetric Cauchy process with characteristic function

    E exp(i xi L_t)=exp(-a t |xi|),       a>0.

The corresponding raw Levy density is (a/pi)|w|^(-2)dw. For

    V_t=w+L_t,
    Y_t=y+t w+integral_0^t L_r dr,

the random integral has characteristic exponent a t^2 |xi|/2. Indeed, its
stochastic-integral representation has coefficient t-r, and integrating
a|xi|(t-r) over 0<r<t gives the claimed exponent. Fourier inversion of
exp(-b|xi|) gives the density b/[pi(b^2+x^2)]. Hence the integrated density
of Y_t at zero is

    U_a(y,w)=integral_0^infinity
        (a t^2/2)/[pi((y+t w)^2+(a t^2/2)^2)] dt.       (COH1)

For y!=0 this integral is finite. It has kinetic homogeneity -1:

    U_a(r^2 y,rw)=r^(-1)U_a(y,w),       r>0.

For y>0 set c=a/2 and z=w/sqrt(y). Substituting t=sqrt(y)tau and then
r=1/tau gives

    U_a(y,w)=y^(-1/2)u_a(z),
    u_a(z)=(c/pi) integral_0^infinity
                        1/[(r^2+zr)^2+c^2] dr.         (COH2)

For y<0 use U_a(y,w)=U_a(-y,-w).

The expression describes the integrated density at positive times. Values
assigned exactly on y=0 depend on the chosen convention for an initial
transverse crossing in a mollified occupation/local-time functional; the
two one-sided traces below do not have that ambiguity.

## COH2. Unequal projective endpoint traces are required

For large z>0, the root at r=0 in (COH2) gives

    u_a(z) ~ 1/(2z).

For z<0, the same boundary root and the additional interior root r=-z give

    u_a(z) ~ 3/(2|z|).

These constants can be justified by splitting the r-integral into fixed
relative neighborhoods of the roots and their complement, scaling each
root neighborhood by c/|z|, and using dominated convergence; the complement
is o(1/|z|). Equivalently the even-part identity below checks their sum, and
the outgoing r=0 scaling gives the first constant.

Therefore for W>0,

    U_a(0+,W)=1/(2W),
    U_a(0-,W)=3/(2W),
    W[U_a(0+,W)-U_a(0-,W)]=-1.                        (COH3)

For W<0 the same signed relation follows by reflection. The distributional
transport derivative consequently has the desired -delta(y) contribution.
Thus a degree -1 hyperplane occupation potential must allow an incoming/
outgoing jump at the projective boundary. The equal endpoint condition used
for continuous positive/log Holder costs is inappropriate for this source.

## COH3. Exact even part and its centered sign change

Set

    B(z)=sqrt(z^4/16+c^2),
    E_a(z)=[u_a(z)+u_a(-z)]/2.

Combining the two half-line integrals in (COH2), shifting r by z/2, and
evaluating the positive quartic integral gives

    E_a(z)=sqrt(2B(z)+z^2/2)/(4B(z))
          =(1/2) Re (z^2/4+i c)^(-1/2).              (COH4)

The branch in the complex expression is the principal branch, whose argument
lies between zero and pi/2 before taking the negative half power. The quartic
identity used here is

    integral_R 1/(r^4+A r^2+B^2) dr
                         =pi/[B sqrt(2B+A)]

for B>0 and 2B+A>0. In the present application A=-z^2/2 and
B^2=z^4/16+c^2, so the condition holds. This identity follows by scaling
r=sqrt(B)t and the elementary reciprocal substitution t->1/t in the
integral of 1/(t^4+(A/B)t^2+1).

In particular

    u_a(0)=E_a(0)=1/(2sqrt(a)),
    E_a(z)-E_a(0)=z^2/(16sqrt(2)c^(3/2))+O(z^4)

near zero, whereas E_a(z) tends to zero as |z| tends to infinity. Thus the
centered increment q_a(z)=E_a(z)-E_a(0) has nonzero positive and negative
parts. No numerical sign check is needed.

## COH4. The exact zero-velocity extremal defect

Both parts of q_a(z)|z|^(-2) are integrable. Direct integration by parts in
the complex representation proves

    integral_R q_a(z)|z|^(-2) dz=0.                  (COH5)

Here are the details, including the constants. The left side is

    Re integral_0^infinity
       [(z^2/4+i c)^(-1/2)-(i c)^(-1/2)] z^(-2) dz.

The boundary terms vanish at zero and infinity. After integration by parts
it becomes

    -(1/4) Re integral_0^infinity (z^2/4+i c)^(-3/2) dz
       =-(1/2) Re integral_0^infinity (r^2+i c)^(-3/2) dr
       =-(1/2) Re (1/(i c))=0.

The last integral is evaluated by differentiating
r/[(i c)sqrt(r^2+i c)]; its limits are zero and 1/(i c).

Let

    P_a=integral_R (q_a(z))_+ |z|^(-2) dz.

Then 0<P_a<infinity and, by (COH5), the negative part has the same integral.
For any raw ellipticity constants 0<lambda<Lambda, the increment-even
extremal operator at the source y=1,w=0 therefore equals

    M^+ U_a(1,0)=(Lambda-lambda)P_a>0.                (COH6)

The transport contribution W partial_y U_a is zero at that source, and the
hyperplane source delta(y) vanishes there. Thus U_a is NOT a supersolution
of -(W partial_y+M^+)U>=delta(y), for any a>0 and any nonzero contrast.

This failure is realized by one admissible even row: take its amplitude
Lambda where q_a(w)>0 and lambda where q_a(w)<0 (arbitrary allowed values
on the zero set). It is not merely a formal inequality of upper bounds.

Scaling in (COH2) shows P_a=a^(-1)P_1. Increasing a makes the defect small
but never changes its positive sign at finite a. Multiplying U_a by a
positive constant likewise cannot repair it.

## Consequence for the receiver-trace route

A universal negative-degree occupation supersolution is still a meaningful
distinct route: if available with the right initial integrability and killed
comparison, it could control the product of spatial densities. The free
Cauchy potential supplies the exact source/boundary calibration, but its
profile must be modified to overcome (COH6). The positive/log coupling shape
obstructions elsewhere do not themselves settle this different problem.
