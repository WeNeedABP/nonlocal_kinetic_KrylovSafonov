# Removing the tilted-posterior loss from binary entropy dissipation

Date: 2026-10-28. Author: `/root/row_budget`.
Status: complete short auxiliary candidate; independent audit requested.
This strengthens BSD's reusable conclusion and leaves its frozen proof
unchanged. It does not supply a spatial communication argument.

## BRC1. A quantitative relative-entropy triangle with bounded tilt

Let P,R,Q be probability vectors on a finite alphabet, with

    theta P_i <= R_i <= theta^(-1)P_i, 0<theta<=1.

Set A=2/theta, and S=(A R-P)/(A-1), a probability vector. The exact
mixture identity R=P/A+(1-1/A)S gives

    KL(P||Q)+(A-1)KL(S||Q)
       =A KL(R||Q)+KL(P||R)+(A-1)KL(S||R).

Drop the nonnegative second term on the left and use KL<=chi-square
on the two final terms. Since S-R=(R-P)/(A-1),

    KL(P||Q) <= A KL(R||Q)
             +[1+1/(A-1)] sum_i (P_i-R_i)^2/R_i.  (BRC1.1)

This is valid with extended relative entropies; zero coordinates are
handled by their common support and the usual zero-mass convention.
It is not an unrestricted triangle inequality for relative entropy.

For Bernoulli parameters b,r, the remainder equals
[1+1/(A-1)](b-r)^2/[r(1-r)]. In BSD's notation, r is the tag posterior
after multiplying by k-c. The two branch rate means lie in [m,M], where
m=lambda/2 and M=Lambda-lambda/2. Hence

    theta b<=r<=theta^(-1)b,
    theta(1-b)<=1-r<=theta^(-1)(1-b), theta=m/M.

Since r-b=e/a and |e|<=(Lambda-lambda)b(1-b),

    (r-b)^2/[r(1-r)] <= C b(1-b).                  (BRC1.2)

Therefore, for EVERY receiving posterior b' in [0,1],

    KL(b||b') <= A KL(r||b')+C b(1-b).            (BRC1.3)

The coefficient C is structural; there is no dependence on b,b', the
observation, the increment or the phase law. This addresses exactly the
large-jump tilted-posterior distinction retained in BSD5.

## BRC2. Full original-kernel posterior information energy

Under BSD's hypotheses define the full vertical posterior energy

    J_actual(h)=integral p_h(z)a_h(z,w)
                   KL(b_h(z)||b_h(z+(0,w))) dz nu(dw).

Here a_h=E[k-c|O_h,alive], c=lambda/2, is the coefficient left after
SE's triangular commutator. If the literal full coefficient
bar_k_h=E[k|O_h,alive] is desired, then
bar_k_h<= (2Lambda/lambda) a_h. Thus every conclusion below also holds
for the energy weighted by bar_k_h, with that explicit structural factor.
The phrase original-kernel refers to the actual arbitrary coefficient,
not to identifying a_h with bar_k_h.

For |w|<h^(1/sigma) this is precisely BSD's J_small. For the other
increments multiply BRC1.3 by p_h a_h and integrate. The radial tail
has mass C/h, while a_h is bounded, so

    J_actual(h) <= A[J_small(h)+J_large(h)]+C D_h/h. (BRC2.1)

BSD5.2 now yields

    integral_0^T integral_0^H
       [J_actual(h)+J_(M_h-B_h)(p_h,b_h)] dh dt
      <=C integral_0^T integral_0^H D_h(t) dh/h dt
        +C_K H(1+log(1/H))
        +C H integral log(1+|z|) kappa(dt,dz).      (BRC2.2)

The harmless H log2 term is absorbed. Thus the FULL original-kernel
vertical Bernoulli relative-entropy dissipation, including every radial
scale, has a finite integral and a vanishing microscopic h-tail.
Because a_h>=lambda/2, the same assertion holds after replacing a_h by
one. The tilted departure label has been removed with an explicit paid
error, rather than silently identified with the ordinary posterior.

Equivalently the physical entropy inequality can retain (1/A) times
the full J_actual and J_(M_h-B_h), with adverse error C D_h/h and the
same actual killing-information measure. This follows directly from
BSD3's edge identity and BRC1.3.

## BRC3. Scope

This removes one concrete information-theoretic loss and provides the
full vertical posterior KL energy for arbitrary original coefficients.
It does not add a negative power of h to the integrated estimate, nor
give a structural smallness at a macroscopic smoothing horizon. The
perfect spatial-label trace and ARE's signed reveal boundary remain
compatible with the statement. A communication or carrier-exclusion
argument remains necessary for the unrestricted target.

Dependencies: row_binary_shannon_dini_interface.md BSD3--5. BRC1 is
proved here from the mixture identity and log u<=u-1.
