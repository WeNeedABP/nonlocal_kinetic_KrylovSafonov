# Bounded transpose defect: an inhomogeneous sector and Holder extension

Date: 2026-10-25. Author: `/root/radial_physical_entropy`.
Status: complete auxiliary extension candidate, dependent on the independently
audited all-order balanced proof mechanism in BAH; review requested.
This remains a proper subclass of the original target.

## BDH1. Exact hypothesis and statement

Use the target's d,s,lambda,Lambda,D,Q,f,h and sigma=2s. Assume a measurable
global velocity extension of the kernel agreeing with every original row
at v in B_1, retaining increment evenness and the same stable bounds.
Replace exact balance by a bounded distributional transpose defect: there
exists a measurable function b(t,x,v), with ||b||_infinity<=M<infinity, such
that for almost every (t,x) and every compact smooth phi,

    integral L_(t,x)phi(v)dv=integral b(t,x,v)phi(v)dv.       (BDH1.1)

No pointwise transpose PV or first-moment assumption is imposed. Then the
target-shaped Euclidean Holder estimate holds with constants

    alpha,C depending only on d,s,lambda,Lambda,M.           (BDH1.2)

The norm and domain are precisely those in the target. When M=0 this is
BAH1. The extension is quantitative but does not settle the target, which
does not bound b or even assume that its distributional defect is a function.

## BDH2. Product identity, coercivity, and inhomogeneous sector

For E(f,g)=-integral(Lf)g, the product identity now reads

    E(f,g)+E(g,f)=integral Gamma_K(f,g)-integral b fg.        (BDH2.1)

It follows that

    E(f,f)>=(lambda/2) integral integral (delta_w f)^2 nu(dw)dv
                                    -(M/2)||f||_2^2.       (BDH2.2)

Here nu(dw)=|w|^(-d-sigma)dw. The sign is fixed by the convention
integral Lphi=integral b phi; a positive b subtracts from coercivity.

The sector conclusion is

    |E(f,g)|<=C(d,sigma)(Lambda+M)||f||_(H^s)||g||_(H^s).
                                                               (BDH2.3)

To prove it, use an inhomogeneous smooth Littlewood--Paley decomposition
f=sum_(j>=0) f_j, with the low block supported in |xi|<=C and subsequent
blocks at |xi| comparable to 2^j. The evenness bound

    ||Lf_j||_2<=C Lambda 2^(sigma j)||f_j||_2

holds also for j=0, by its second-difference estimate. For j<=k use this
outgoing bound directly. For j>k exchange the form by BDH2.1. The mixed
increment term and the exchanged outgoing term have exactly the summable
dyadic decay proved in BSC3. The extra term is bounded by

    M||f_j||_2||g_k||_2.

With a_j=2^(sj)||f_j||_2 and c_k=2^(sk)||g_k||_2, its entire double sum is
at most

    M (sum_(j>=0)2^(-sj)a_j)(sum_(k>=0)2^(-sk)c_k)
       <=C(s)M ||a||_(ell^2)||c||_(ell^2).

The low block is essential: the homogeneous negative-frequency sum would
not be controlled in this way. The finite-sum limit and density passage
are as in BSC3. This proves BDH2.3 with no base-variable regularity.

## BDH3. The direct truncation proof survives with a lower-order term

The smooth outgoing estimate and convexity inequality are unchanged,
because they use only increment evenness and positivity. The compact
localized truncation G=(u+phi-1)_+ therefore still satisfies exactly

    (T-L)G<=C delta^(-2)1_(G>0).                             (BDH3.1)

For the global energy estimate, BDH2.2 adds at most (M/2)||G||_2^2 to the
right side. Gronwall supplies

    sup_t ||G(t)||_2^2+||G||_(L^2_(t,x) H_v^s)^2
       <=C(d,sigma,lambda,Lambda,M,T)
                          [||G(0)||_2^2+||H||_2^2].         (BDH3.2)

The inhomogeneous sector BDH2.3 controls LG in L^2_(t,x)H_v^(-s).
The same fractional Kolmogorov argument then gives an Lp gain with p>2
depending only on d,s. The first De Giorgi iteration in BAH4 is unchanged,
with its smallness threshold now allowed to depend on M and the bounded
time interval. A positive-part comparison has zero initial energy and
obeys d||G||_2^2/dt<=M||G||_2^2, so the maximum principle is unchanged.

The barrier construction in BAH5 never uses b: its constants still depend
only on d,s,lambda,Lambda. Thus the propagation argument combines the same
barrier with the new first De Giorgi constants. The weak Harnack and
oscillation constructions in BAH6 consequently remain available, with the
scale qualification in the next section.

## BDH4. Scaling qualification and uniform local application

For a kinetic translation and scale r, the transformed defect is

    b_r(t,x,v)=r^sigma b(t0+r^sigma t,
                        x0+r^(1+sigma)x+r^sigma t v0, v0+rv).
                                                               (BDH4.1)

This is obtained directly by testing BDH1.1 after the change of variables.
In particular ||b_r||_infinity<=r^sigma M. The class with the bound M is
closed under contraction r<=1; it is not exactly scale invariant under
arbitrarily large dilations. No such invariance is claimed.

Only bounded physical scales occur when the propagation/covering argument
is used to prove an interior estimate on the unit cylinder. More precisely,
the stacked cylinders in source Corollary 9.3 have physical radius comparable
to (t-t0+r^sigma)^(1/sigma). Its application in Section 11.1 has
0<t-t0<=1 and 0<r<=1, so these radii are bounded by a constant depending
only on sigma. The larger spatial/velocity domain required for each barrier
has radius R_1 times that scale, where R_1 depends only on d,s and the
fixed geometric input. Thus every preliminary use of a dilation larger
than one replaces M by at most C(d,s)M. One may fix that enlarged bound
once at the beginning of the unit-scale weak Harnack proof.

Subsequent oscillation steps contract scales, so the bound cannot increase.
Equivalently, repeat the propagation statement only for cylinders of physical
radius at most this fixed geometric constant; these are precisely the ones
used by the local covering proof. This avoids importing the unrestricted
all-scale form of source Corollary 9.2 with an incorrect fixed M.

Finally use the same fixed compact kinetic cylinders as BAH7/BSH4 to handle
the target's local classical domain and essential norms. Their scales are
structural and at most one; the source norm rescales by r^sigma, and the
defect does as in BDH4.1. The Euclidean conversion is unchanged. This proves
BDH1.2, subject only to the independent verification of the common BAH
propagation/oscillation proof substitution, not to any additional bound on
transpose first moments.

## BDH5. What this says about the unresolved general problem

The defect identity isolates the exact lost estimate outside the subclass:
the signed term integral b fg must be controlled at the energy scale.
For the balanced kernels it is identically zero; for bounded b it is a
lower-order L2 term. Arbitrary target kernels may have a transpose defect
of full order sigma, so BDH2.3 cannot be inferred from lambda,Lambda alone.
The additional M dependence is substantive and cannot be omitted.
