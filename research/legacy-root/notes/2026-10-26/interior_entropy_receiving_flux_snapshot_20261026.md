# Interior entropy dissipation does not by itself pay the receiving flux

Date: 2026-10-26. Author: `/root/quantitative_coupling`.
Status: complete snapshot diagnostic, self-checked; separate audit pending.

This refines RET5 `receiving_energy_transfer_diagnostic_20261026.md`,
read completely, frozen `d4a3d8252e9a43fd6a3bfc6b9488fdb1c807534d`, in
response to the proposed interior pair-tube entropy route. PET was also
read completely, frozen `6319f99ce6dc295f32bbd574513d864d98516be5`.

The examples below have vanishing FULL receiving Gamma, exact low/high
endpoint fibers, and zero outgoing endpoint energy. Nevertheless the
signed averaged receiving generator of any chosen nonconstant scalar
entropy diverges, with either sign available. They are NOT solutions
with uniformly bounded kinetic source, so do not refute the target or
a genuinely actual-time estimate exploiting that equation.

## IEF1. The entropy identity retains a second full receiving term

For a scalar C2 entropy eta and any increment-even receiving kernel,

    L_K eta(f)=eta'(f)L_K f+R_eta(f),
    R_eta(f)=integral [eta(f')-eta(f)-eta'(f)(f'-f)]K dw.

Convex eta has R_eta>=0. For e(c)=c(1-c), R_e=-Gamma_K(f), hence

    e'(f)L_K f=L_K e(f)+Gamma_K(f).

In a backward moving-tube identity the receiving contribution is minus
the expression on the right. Retaining the favorable Gamma term while
discarding L_K e(f) is therefore not a valid entropy estimate. The
calculation below rules out paying that remaining term merely by a
uniform multiple or a vanishing modulus of the receiving Gamma.

## IEF2. A small oscillation with a large signed entropy generator

Fix sigma in (0,2), contrast 0<gamma<1, and a nonconstant C2 function
eta on [0,1]. There is a c in (0,1) with eta'(c)!=0. Choose a smooth
velocity cutoff chi with compact support strictly inside (-1,1), equal
to one near the compact support of a smooth receiving probability
density H. Let

    f_n(u)=c+a_n chi(u)sin(nu),
    K_n^s(u,w)=[1+s gamma sin(nu)]|w|^(-1-sigma),  s in {-1,1}.

Take n large and a_n<=min(c,1-c)/2. Then 0<=f_n<=1 globally, and both
signs of kernel obey the same fixed ellipticity tuple (1-gamma,1+gamma)
and exact increment evenness. Write L_0 for the unit stable generator.
On the support of H, the fixed cutoff margin gives

    L_0 f_n(u)=-c_sigma a_n n^sigma sin(nu)+O(a_n),
    c_sigma=2 integral_0^infinity (1-cos r)r^(-1-sigma)dr>0. (IEF2.1)

The remainder is uniform in n and u. It is a tail integral outside the
fixed region where chi=1, as in RET5.

Taylor expand eta(f_n)=eta(c)+eta'(c)(f_n-c)+q_n. Direct differentiation
and bounded eta'' give

    ||q_n||_infinity<=C a_n^2,
    ||q_n''||_infinity<=C a_n^2 n^2.

Splitting the symmetric stable integral at |w|=1/n therefore yields

    ||L_0 q_n||_infinity<=C a_n^2 n^sigma.              (IEF2.2)

The same split using ||f_n'||_infinity<=C a_n n and bounded oscillation
gives the FULL energy bound, uniformly at every receiving velocity,

    Gamma_(K_n^s)(f_n)(u)<=C a_n^2 n^sigma.             (IEF2.3)

Smooth compact receiving averaging has integral H sin(nu)=O_N(n^-N)
and integral H sin^2(nu)=1/2+O_N(n^-N). Multiplying IEF2.1--2 by the
coefficient and H consequently proves

    integral H(u)L_(K_n^s) eta(f_n)(u)du
      =-s (gamma c_sigma/2) eta'(c) a_n n^sigma
         +O(a_n)+O(a_n^2 n^sigma)+O_N(a_n n^(sigma-N)). (IEF2.4)

Choose a_n=n^(-3sigma/4). The leading magnitude tends to infinity as
n^(sigma/4), whereas the full receiving energy in IEF2.3 tends to zero
as n^(-sigma/2). Taking the two values of s gives both signs of the
divergent flux, with the ellipticity constants unchanged. The conclusion
applies in particular to e(c)=c(1-c), by choosing c different from 1/2.

## IEF3. Exact low/high endpoint fibers and zero endpoint energy

Fix a tube width l>0. Choose a smooth F:[0,1]->[0,1] equal to zero near
0 and one near 1, and equal to the above c on a nonempty interior
interval. Choose 0<=theta<=1, smooth, nonzero, and compactly supported
strictly inside that plateau. On the tube 0<=x<=l set

    f_(n,l)(x,u)=F(x/l)+a_n theta(x/l)chi(u)sin(nu).

Extend F constantly beyond the endpoints and theta by zero. For large
n this is smooth and takes values in [0,1]. Its complete velocity
fibers at x=0 and x=l are exactly zero and one. Thus their outgoing
Gamma is zero at EVERY source velocity, for the same kernels K_n^s.

At each x in theta's support, the previous calculation applies with
amplitude a_n theta(x/l), while F=c. Outside that support the function
is constant in velocity. It follows that

    (1/l) integral_0^l integral H Gamma_(K_n^s)(f_(n,l))du dx
                                             <=C a_n^2 n^sigma ->0,

    (1/l) integral_0^l integral H L_(K_n^s)eta(f_(n,l))du dx
      =-s (gamma c_sigma/2)eta'(c)
          [integral_0^1 theta(y)dy] a_n n^sigma
            +o(a_n n^sigma).                         (IEF3.1)

This is exactly an interior receiving entropy flux through an ordered
low/high tube, with the claimed divergence and both signs. Constants
in the normalized formulas do not depend on l. A shrinking sequence of
widths can therefore also be used, but no actual source laws or time
persistence are thereby supplied.

## IEF4. Mathematical scope

The generator here is nondivergence form. Its rapidly varying bounded
source coefficient multiplies the leading oscillation; smooth receiving
averaging cannot move it freely onto the smooth density H. The chain
identity's Bregman remainder has size O(a_n^2 n^sigma), while its
retained L_K eta(f) term has signed size a_n n^sigma. Thus a positive
receiving Gamma cannot absorb that full term by a snapshot argument,
even when the exact endpoint fibers and endpoint source energies are
ideal.

Declaring these fields stationary would give the kinetic source
h=u partial_x f-L_K f, whose norm is not uniformly bounded: the
collision amplitude grows like a_n n^sigma, in addition to the spatial
transition scale. The target and any upper comparison using the full
actual-time PDE information are therefore not contradicted. The exact
remaining obligation is still an estimate of the signed receiving flux
on the actual near-extremal tube laws, or an alternative mechanism that
retains and controls that term.
